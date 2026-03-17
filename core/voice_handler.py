import speech_recognition as sr
from gtts import gTTS
import os
import tempfile
import uuid

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()

    def stt(self, audio_file_path):
        """Converts spoken audio to text, localized for Indian English."""
        if not audio_file_path:
            return ""
            
        try:
            with sr.AudioFile(audio_file_path) as source:
                # noise reduction
                self.recognizer.adjust_for_ambient_noise(source, duration=0.2)
                audio_data = self.recognizer.record(source)
                
            # Use Google Web Speech API (Free, but requires internet)
            text = self.recognizer.recognize_google(audio_data, language="en-IN")
            return text
        except sr.UnknownValueError:
            return "I could not understand the audio. Please speak clearly or type your question."
        except sr.RequestError as e:
            return f"Could not request results; {str(e)}"
        except Exception as e:
            return f"Error processing audio: {str(e)}"

    def tts(self, text, slow=False):
        """Converts text back to spoken audio using gTTS and saves to a temp file."""
        if not text:
            return None
            
        try:
            tpl_file = os.path.join(tempfile.gettempdir(), f"response_{uuid.uuid4().hex}.mp3")
            tts = gTTS(text=text, lang="en", tld="co.in", slow=slow)
            tts.save(tpl_file)
            return tpl_file
        except Exception as e:
            print(f"TTS Error: {e}")
            return None
