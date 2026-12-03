# Crowd Density Detection using RTSP, FFmpeg & MediaMTX

## 📌 Overview

A real-time crowd density monitoring project that uses RTSP video streaming, FFmpeg, and MediaMTX server to process and transmit video streams for crowd detection and monitoring.

## 🚀 Features

- Real-time video streaming using RTSP
- Video processing using FFmpeg
- RTSP stream management using MediaMTX
- Crowd detection using computer vision
- Live person counting and crowd monitoring

## 🛠️ Technologies Used

- Python
- OpenCV
- RTSP
- FFmpeg
- MediaMTX
- YOLO / Ultralytics

## 📂 Project Structure

```text
Crowd-Density-Detection/
├── README.md
├── requirements.txt
├── .gitignore
├── main.py
├── crowd_detection.py
├── video_stream.py
├── mediamtx.yml
└── assets/
    └── demo.png
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Fejil-Francis/Crowd-Density-Detection.git
cd Crowd-Density-Detection
```

### 2. Create a Virtual Environment (Optional)

```bash
python -m venv venv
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

Example FFmpeg command to stream a video file to MediaMTX:

```bash
ffmpeg -re -stream_loop -1 -i input.mp4 -c:v libx264 -preset ultrafast -f rtsp rtsp://localhost:8554/live
```

Replace `input.mp4` with your video file.

The RTSP stream URL is:

```text
rtsp://localhost:8554/live
```

You can access the stream using VLC Media Player or your Python application.

## ▶️ Running the Project

After starting MediaMTX and the RTSP stream, run:

```bash
python3 drtsp.py
```

Make sure the RTSP URL in your code matches the stream URL.

## 🎯 Applications

- Crowd monitoring in public places
- Event crowd management
- Smart city surveillance
- Public safety monitoring
- Real-time video analytics

## 🔮 Future Improvements

- Crowd density classification
- Multiple camera support
- Real-time monitoring dashboard
- Overcrowding alerts
- Improved detection accuracy
