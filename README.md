# RTSP Reader

Production Ready RTSP Reader built using Python and OpenCV.

---

## Features

- RTSP Streaming
- OpenCV Video Reader
- FPS Calculation
- Automatic Reconnection
- Snapshot Capture
- Logging
- Exception Handling
- Docker
- Docker Compose
- OOP Design

---

## Folder Structure

```
RTSP_READER/

config.py

logger_config.py

utils.py

statistics.py

base_reader.py

rtsp_reader.py

main.py

exceptions/

logs/

snapshots/

reports/
```

---

## Install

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
docker compose up
```
  
Stop

```bash
docker compose down
```

---

## Controls

| Key | Action |
|------|--------|
| S | Capture Snapshot |
| Q | Quit |

---

## Author

Pathan Mohammed Akram Khan