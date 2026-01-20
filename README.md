# Firmware Analyzer Service

FastAPI-based firmware analysis service integrating FirmAE.

## Features
- POST /analyze_firmware
- GET /status/{task_id}
- Async job execution
- Progress tracking
- FirmAE integration via Docker
- Timeout and error handling

## Notes on FirmAE Behavior
FirmAE is a research-oriented firmware emulation framework.
Analysis success depends on firmware architecture and vendor boot mechanisms.

Possible outcomes:
- Full emulation
- Partial emulation
- Timeout / failure

The service handles all outcomes deterministically.

## Run
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000

##API Docs
Open http://localhost:8000/docs


