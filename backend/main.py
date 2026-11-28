from fastapi import FastAPI, Depends, HTTPException, UploadFile,File
from sqlalchemy.orm import Session
from pydantic import BaseModel
import shutil
import os
from backend.whisper_service import transcribe_audio
from backend.database import Base, engine, SessionLocal
from backend import models

app = FastAPI()

# Create database tables
Base.metadata.create_all(bind=engine)


# Request data structure
class TranscriptionCreate(BaseModel):
    language: str
    transcribed_text: str


# Database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home API
@app.get("/")
def home():
    return {"message": "Speech to Text API is running"}


# CREATE API
@app.post("/transcriptions")
def create_transcription(
    data: TranscriptionCreate,
    db: Session = Depends(get_db)
):
    new_transcription = models.Transcription(
        language=data.language,
        transcribed_text=data.transcribed_text
    )

    db.add(new_transcription)
    db.commit()
    db.refresh(new_transcription)

    return new_transcription
# AUDIO UPLOAD API
@app.post("/upload-audio")
def upload_audio(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    file_path = None

    try:
        # Validate file format
        if not file.filename.lower().endswith((".wav", ".mp3", ".m4a")):
            raise HTTPException(
                status_code=400,
                detail="Invalid audio file format"
            )

        file_path = f"temp_{os.path.basename(file.filename)}"

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Check empty file
        if os.path.getsize(file_path) == 0:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # Convert audio to text
        result = transcribe_audio(file_path)

        new_transcription = models.Transcription(
            language=result["language"],
            transcribed_text=result["transcribed_text"]
        )

        db.add(new_transcription)
        db.commit()
        db.refresh(new_transcription)

        return new_transcription

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Audio processing failed"
        )

    finally:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
# GET API
@app.get("/transcriptions")
def get_transcriptions(db: Session = Depends(get_db)):
    transcriptions = db.query(models.Transcription).all()
    return transcriptions
# GET API - Single Transcription
@app.get("/transcriptions/{transcription_id}")
def get_transcription(
    transcription_id: int,
    db: Session = Depends(get_db)
):
    transcription = db.query(models.Transcription).filter(
        models.Transcription.id == transcription_id
    ).first()

    if transcription is None:
        raise HTTPException(
            status_code=404,
            detail="Transcription not found"
        )

    return transcription
class TranscriptionUpdate(BaseModel):
    language: str
    transcribed_text: str
# PUT API - Update Transcription
@app.put("/transcriptions/{transcription_id}")
def update_transcription(
    transcription_id: int,
    data: TranscriptionUpdate,
    db: Session = Depends(get_db)
):
    transcription = db.query(models.Transcription).filter(
        models.Transcription.id == transcription_id
    ).first()

    if transcription is None:
        raise HTTPException(
            status_code=404,
            detail="Transcription not found"
        )

    transcription.language = data.language
    transcription.transcribed_text = data.transcribed_text

    db.commit()
    db.refresh(transcription)

    return transcription
# DELETE API
@app.delete("/transcriptions/{transcription_id}")
def delete_transcription(
    transcription_id: int,
    db: Session = Depends(get_db)
):
    transcription = db.query(models.Transcription).filter(
        models.Transcription.id == transcription_id
    ).first()

    if transcription is None:
        raise HTTPException(
            status_code=404,
            detail="Transcription not found"
        )

    db.delete(transcription)
    db.commit()

    return {"message": "Transcription deleted successfully"}
