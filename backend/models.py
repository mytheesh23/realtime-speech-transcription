from sqlalchemy import Column, Integer, String, Text
from backend.database import Base


class Transcription(Base):
    __tablename__ = "transcriptions"

    id = Column(Integer, primary_key=True, index=True)
    language = Column(String(50))
    transcribed_text = Column(Text)