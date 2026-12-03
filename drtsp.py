import os
import time
import cv2
from ultralytics import RTDETR

# --------------------------------------------------------
# Optimizing OpenCV RTSP Transport Backend
# --------------------------------------------------------
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;tcp|timeout;5000000"

# --------------------------------------------------------
# Load RT-DETR model
# --------------------------------------------------------
model = RTDETR("rtdetr-l.pt")

# --------------------------------------------------------
# RTSP INPUT / FILE OUTPUT SETUP
# --------------------------------------------------------
rtsp_input = "rtsp://localhost:8554/live"
output_filename = "traffic7_density_analysis_output.avi"

cap = cv2.VideoCapture(rtsp_input, cv2.CAP_FFMPEG)

if not cap.isOpened():
    print("Error : Cannot open RTSP input stream")
    exit()

# Set internal buffer size to 1 to reduce lag
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# --------------------------------------------------------
# Read video properties
# --------------------------------------------------------
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
target_fps = cap.get(cv2.CAP_PROP_FPS)

if target_fps <= 1 or target_fps > 60:
    target_fps = 25.0

print(f"Resolution : {width} x {height} | FPS : {target_fps}")

# --------------------------------------------------------
# VideoWriter Setup
# --------------------------------------------------------
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter(output_filename, fourcc, target_fps, (width, height))

if not out.isOpened():
    output_filename = "traffic7_density_analysis_output.mp4"
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(output_filename, fourcc, target_fps, (width, height))

print(f"Recording output to file: {output_filename}")

# --------------------------------------------------------
# Class Filters & Label Maps
# --------------------------------------------------------
vehicle_classes = ["car", "bus", "truck", "motorcycle", "bicycle"]
short_names = {
    "person": "P",
    "car": "C",
    "truck": "TR",
    "bus": "BS",
    "motorcycle": "MC",
    "bicycle": "B",
}


def is_inside(person_box, vehicle_box):
    px1, py1, px2, py2 = person_box
    vx1, vy1, vx2, vy2 = vehicle_box
    person_center_x = (px1 + px2) / 2
    person_center_y = (py1 + py2) / 2
    return vx1 < person_center_x < vx2 and vy1 < person_center_y < vy2


# --------------------------------------------------------
# Main Processing Loop
# --------------------------------------------------------
consecutive_failures = 0
max_failures = 30  # Allow up to 30 frame drops before terminating

try:
    while True:
        loop_start = time.time()

        ret, frame = cap.read()

        # Handle corrupt RTSP frames gracefully instead of quitting immediately
        if not ret or frame is None:
            consecutive_failures += 1
            print(f"Warning: Corrupt/missing frame ({consecutive_failures}/{max_failures})")
            if consecutive_failures >= max_failures:
                print("Stream disconnected or ended permanently.")
                break
            time.sleep(0.01)
            continue

        consecutive_failures = 0  # Reset counter on successful read

        results = model(frame, conf=0.4, verbose=False)
        annotated = frame.copy()

        persons = []
        vehicles = []

        # Process detections
        for result in results:
            for box in result.boxes:
                cls = int(box.cls[0])
                name = model.names[cls]
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                if name == "person":
                    persons.append([x1, y1, x2, y2])
                    color = (0, 255, 0)
                elif name in vehicle_classes:
                    vehicles.append([x1, y1, x2, y2])
                    color = (255, 0, 0)
                else:
                    continue

                label = short_names.get(name, name)

                # Draw bounding box
                cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)

                # Draw label tag
                (tw, th), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                cv2.rectangle(annotated, (x1, y1 - th - 10), (x1 + tw + 8, y1), color, -1)
                cv2.putText(
                    annotated,
                    label,
                    (x1 + 4, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (255, 255, 255),
                    2,
                )

        # Count outdoor persons
        outdoor_persons = sum(
            1 for p in persons if not any(is_inside(p, v) for v in vehicles)
        )
        vehicle_count = len(vehicles)
        total_objects = outdoor_persons + vehicle_count

        # Determine density state
        if outdoor_persons > 15 or vehicle_count > 10:
            density, density_color = "HIGH", (0, 0, 255)
        elif outdoor_persons >= 10 or vehicle_count > 5:
            density, density_color = "MEDIUM", (0, 255, 255)
        else:
            density, density_color = "LOW", (0, 255, 0)

        # Information HUD Panel
        cv2.rectangle(annotated, (10, 10), (320, 160), (40, 40, 40), -1)
        cv2.putText(annotated, f"Outdoor Persons : {outdoor_persons}", (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(annotated, f"Vehicles : {vehicle_count}", (20, 75), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(annotated, f"Total Objects : {total_objects}", (20, 110), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(annotated, f"Density : {density}", (20, 145), cv2.FONT_HERSHEY_SIMPLEX, 0.8, density_color, 2)

        # Local preview display

        # --------------------------------------------------------
        # Time Sync Algorithm: Prevents fast-forwarded output
        # --------------------------------------------------------
        elapsed_time = time.time() - loop_start
        # Calculate how many frames this iteration represents in real-time
        frames_to_write = max(1, int(round(elapsed_time * target_fps)))

        for _ in range(frames_to_write):
            out.write(annotated)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            print("User requested stop...")
            break

# --------------------------------------------------------
# Cleanup
# --------------------------------------------------------
finally:
    print("\nStopping...")
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Video saved successfully as '{output_filename}'.")