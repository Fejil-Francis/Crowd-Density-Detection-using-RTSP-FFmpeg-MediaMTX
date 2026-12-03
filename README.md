# Crowd Density Detection using RTSP, FFmpeg & MediaMTX

## 📌 Project Overview

This project implements a real-time crowd density monitoring system using video streams transmitted through the **RTSP (Real-Time Streaming Protocol)**.

The system uses **FFmpeg** for video processing and streaming, while **MediaMTX** acts as the RTSP media server to manage and distribute video streams. The video stream can be processed by a crowd detection model to identify people and estimate crowd density in real time.

This project demonstrates the integration of computer vision, video streaming, and real-time media communication for crowd monitoring applications.

## 🏗️ System Architecture

```text
Camera / Video Source
        |
        v
      FFmpeg
  Video Processing
        |
        v
  RTSP Stream
        |
        v
   MediaMTX Server
        |
        v
  RTSP Stream Access
        |
        v
 Crowd Detection Model
        |
        v
 Crowd Density Output
```

## 🚀 Technologies Used

- **RTSP** – Real-time video streaming protocol
- **FFmpeg** – Video processing and stream transmission
- **MediaMTX** – RTSP media server
- **Python** – Application and computer vision development
- **OpenCV** – Video frame processing
- **Computer Vision** – Crowd detection and density estimation

## ⚙️ Features

- Real-time video streaming using RTSP
- Video transmission using FFmpeg
- RTSP stream management through MediaMTX
- Integration with a crowd detection model
- Live crowd monitoring from video streams
- Modular architecture for further development

## 🛠️ Installation and Setup

### 1. Install FFmpeg

Download FFmpeg from:

https://ffmpeg.org/download.html

Verify the installation:

```bash
ffmpeg -version
```

### 2. Install MediaMTX

Download MediaMTX from:

https://github.com/bluenviron/mediamtx

Extract the downloaded package and run the MediaMTX server.

### 3. Configure RTSP Streaming

Configure MediaMTX according to your video source and streaming requirements.

The default RTSP port is:

```text
8554
```

### 4. Start the RTSP Server

Run the MediaMTX executable:

```bash
./mediamtx
```

On Windows:

```powershell
mediamtx.exe
```

### 5. Stream Video using FFmpeg

Example command for streaming a video file:

```bash
ffmpeg -re -stream_loop -1 -i input.mp4 -c:v libx264 -preset ultrafast -f rtsp rtsp://localhost:8554/live
```

Replace `input.mp4` with your video file.

For a live camera or other video source, update the FFmpeg input accordingly.

## 📡 Accessing the RTSP Stream

Once the stream is running, it can be accessed using:

```text
rtsp://localhost:8554/live
```

You can open the stream using VLC Media Player or connect it to your computer vision application.

For remote access, replace `localhost` with the IP address of the machine running MediaMTX.

## 📊 Crowd Density Detection

The RTSP stream can be connected to a computer vision model for real-time crowd detection.

The detection pipeline:

1. Capture video frames from the RTSP stream.
2. Process frames using the crowd detection model.
3. Detect people in the video.
4. Count detected individuals.
5. Estimate crowd density based on the detection results.

## 🎯 Applications

- Public space crowd monitoring
- Event and gathering surveillance
- Smart city applications
- Crowd management and safety
- Real-time video analytics

## 🔮 Future Improvements

- Integration with advanced object detection models
- Crowd density classification (Low, Medium, High)
- Real-time dashboard for crowd monitoring
- Multiple RTSP camera support
- Automated alerts for overcrowding
- Improved detection accuracy in dense environments

