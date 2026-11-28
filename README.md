# Real-Time Speech Transcription System

## Project Overview
This project is a Real-Time Speech Transcription System that converts audio files into text using Faster-Whisper. It provides a FastAPI backend for audio processing and a Streamlit frontend for user interaction.

## Technologies Used
- Python
- FastAPI
- Streamlit
- Faster-Whisper
- SQLite
- SQLAlchemy
- Requests

## Features
- Upload audio files (WAV, MP3, M4A)
- Convert speech into text
- Detect the language
- Store transcription records in SQLite
- View transcription history
- Edit existing transcriptions
- Delete transcription records
- Validate uploaded file formats

## Project Structure
```text
realtime_speech_transcription/
├── backend/
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── whisper_service.py
├── frontend.py
├── requirements.txt
└── speech_transcription.db
```

## Installation

1. Clone or download the project.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Backend

```bash
uvicorn backend.main:app --reload
```

Backend API documentation:

http://127.0.0.1:8000/docs

## Run the Frontend

Open another terminal and execute:

```bash
streamlit run frontend.py
```

Frontend URL:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | /upload-audio | Upload and transcribe audio |
| GET | /transcriptions | Get all transcriptions |
| GET | /transcriptions/{id} | Get transcription by ID |
| PUT | /transcriptions/{id} | Update transcription |
| DELETE | /transcriptions/{id} | Delete transcription |

## Database
SQLite is used to store transcription details, including the transcription ID, detected language, and transcribed text.