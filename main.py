import io
import shutil

import speech_recognition as sr
from pydub import AudioSegment


def _ensure_ffmpeg_available():
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")

    if not ffmpeg or not ffprobe:
        raise RuntimeError(
            "FFmpeg/ffprobe is required to process audio. Install it with: brew install ffmpeg"
        )

    AudioSegment.converter = ffmpeg
    AudioSegment.ffprobe = ffprobe


def transcribe_audio_from_bytes(audio_bytes):
    """Transcribe audio from byte data (webm format)"""
    r = sr.Recognizer()

    try:
        _ensure_ffmpeg_available()

        # Convert webm to wav using pydub
        audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format="webm")

        # Export to wav format for speech recognition
        wav_buffer = io.BytesIO()
        audio.export(wav_buffer, format="wav")
        wav_buffer.seek(0)

        # Transcribe the audio
        with sr.AudioFile(wav_buffer) as source:
            audio_data = r.record(source)
            # Using google speech recognition
            text = r.recognize_google(audio_data)
            return text
    except RuntimeError as e:
        return str(e)
    except sr.UnknownValueError:
        return "Could not understand audio"
    except sr.RequestError as e:
        return f"Error: {e}"
    except Exception as e:
        return f"Processing error: {e}"


if __name__ == '__main__':
    print("Audio transcription module ready")
