from faster_whisper import WhisperModel

model = WhisperModel(
    "base",
    device="cpu",
    compute_type="int8"
)

def transcribe_audio(audio_path):

    segments, info = model.transcribe(
        audio_path,
        beam_size=5
    )

    transcribed_text = ""

    for segment in segments:
        transcribed_text += segment.text + " "

    return {
        "language": info.language,
        "transcribed_text": transcribed_text
    }