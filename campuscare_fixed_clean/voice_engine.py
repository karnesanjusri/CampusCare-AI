import io
import base64
import speech_recognition as sr
from pydub import AudioSegment
from gtts import gTTS

def transcribe_audio(audio_bytes: bytes) -> str:
    """Convert raw recorded audio bytes to transcript via Google Speech API."""
    try:
        # Convert audio bytes (often .webm or .wav) to standard .wav format using pydub
        audio_stream = io.BytesIO(audio_bytes)
        audio = AudioSegment.from_file(audio_stream)
        
        wav_io = io.BytesIO()
        audio.export(wav_io, format="wav")
        wav_io.seek(0)
        
        recognizer = sr.Recognizer()
        with sr.AudioFile(wav_io) as source:
            audio_data = recognizer.record(source)
            text = recognizer.recognize_google(audio_data)
            return text
    except sr.UnknownValueError:
        return ""
    except Exception as e:
        print(f"Error in transcription: {e}")
        return ""

import os
import pyttsx3
import tempfile

def generate_speech(text: str) -> str:
    """Generate TTS MP3 and return its base64 string representation."""
    # First, try cloud-based gTTS (Higher quality)
    try:
        tts = gTTS(text=text, lang='en', slow=False)
        mp3_fp = io.BytesIO()
        tts.write_to_fp(mp3_fp)
        mp3_fp.seek(0)
        
        # Encode as base64 so it can be embedded cleanly
        audio_b64 = base64.b64encode(mp3_fp.read()).decode("utf-8")
        return audio_b64
        
    except Exception as e:
        print(f"Cloud TTS failed ({e}). Falling back to offline voice engine...")
        
        # Fallback to pyttsx3 (Offline, works without internet)
        try:
            engine = pyttsx3.init()
            
            # Create a temporary file to save the audio
            fd, temp_path = tempfile.mkstemp(suffix='.mp3')
            os.close(fd)
            
            engine.save_to_file(text, temp_path)
            engine.runAndWait()
            
            # Read the generated file and encode as base64
            with open(temp_path, "rb") as f:
                audio_b64 = base64.b64encode(f.read()).decode("utf-8")
            
            # Cleanup
            try:
                os.remove(temp_path)
            except:
                pass
                
            return audio_b64
            
        except Exception as ex:
            print(f"Error in Offline TTS generation: {ex}")
            return ""
