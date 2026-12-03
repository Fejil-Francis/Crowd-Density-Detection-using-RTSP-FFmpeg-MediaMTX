# Crowd Density Detection using RTSP, FFmpeg & MediaMTX

## 📌 Overview

A real-time crowd density monitoring project that uses RTSP video streaming, FFmpeg, and MediaMTX server for video transmission and processing. It uses the **RT-DETR (Real-Time Detection Transformer)** model for detecting people and vehicles, counting objects, and classifying crowd levels.

## 🚀 Features

- Real-time video streaming using RTSP
- Video processing using FFmpeg
- RTSP stream management using MediaMTX
- Person and vehicle detection using RT-DETR
- Outdoor person counting and vehicle counting
- Crowd level classification (Low, Medium, High)
- Real-time monitoring with an information dashboard
- Processed video recording

## 🛠️ Technologies Used

- Python
- OpenCV
- RT-DETR (Real-Time Detection Transformer)
- Ultralytics
- RTSP
- FFmpeg
- MediaMTX

## 📂 Project Structure

```text
Crowd-Density-Detection/
├── README.md
├── requirements.txt
├── drtsp.py
└── LICENSE
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Fejil-Francis/Crowd-Density-Detection.git
cd Crowd-Density-Detection
```

### 2. Create a Virtual Environment (Optional)

```bash
python3 -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install FFmpeg

Download FFmpeg from:

https://ffmpeg.org/download.html

Verify installation:

```bash
ffmpeg -version
```

### 5. Install MediaMTX

Download MediaMTX from:

https://github.com/bluenviron/mediamtx

Extract the files and start the server.

**Windows**
```bash
mediamtx.exe
```

**Linux**
```bash
./mediamtx
```

## 📡 RTSP Streaming

Use FFmpeg to stream a video file to MediaMTX:

```bash
ffmpeg -re -stream_loop -1 -i input.mp4 -c:v libx264 -preset ultrafast -f rtsp rtsp://localhost:8554/live
```

Replace `input.mp4` with your video file.

The RTSP stream URL is:

```text
rtsp://localhost:8554/live
```

The stream can be accessed using VLC Media Player or the Python application.

## ▶️ Running the Project

After starting MediaMTX and the RTSP stream, run:

```bash
python3 drtsp.py
```

Make sure the RTSP URL in the code matches the stream URL.

## 🤖 Model Used

**RT-DETR-L (Real-Time Detection Transformer)**

RT-DETR is a real-time object detection model based on transformer architecture. The RT-DETR-L variant is used to detect people and vehicles in the incoming video stream.

The detected objects are used for counting and heuristic crowd-level classification.

## 🎯 Applications

- Crowd monitoring in public places
- Traffic and pedestrian monitoring
- Event crowd management
- Smart city surveillance
- Public safety monitoring
- Real-time video analytics

## 🔮 Future Improvements

- Multiple camera support
- Real-time monitoring dashboard
- Automated overcrowding alerts
- Improved detection accuracy
- Enhanced crowd density estimation


---

