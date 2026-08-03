# RTSP Reader

## Project Overview

Production-ready RTSP Reader developed using Python and OpenCV.

---

## Features

- Read RTSP Stream
- Display Live FPS
- Auto Reconnect
- Snapshot Capture
- Logging
- Exception Handling
- OOP Design
- Docker Support
- Docker Compose

---

## Technologies

- Python
- OpenCV
- NumPy
- Docker
- Docker Compose
- Git
- GitHub

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Run

```bash
python main.py
```

---

## Docker

Build

```bash
docker build -t akramkhan18/rtsp-reader:v1.0 .
```

Run

```bash
docker run --name rtsp-reader-container akramkhan18/rtsp-reader:v1.0
```

---

## Docker Compose

```bash
docker compose up
```

```bash
docker compose down
```

---

## Folder Structure

```
RTSP_Reader
│
├── logs
├── snapshots
├── exceptions
├── config.py
├── logger_config.py
├── base_reader.py
├── rtsp_reader.py
├── main.py
├── Dockerfile
├── docker-compose.yml
└── README.md
```