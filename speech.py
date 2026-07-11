import sys
from typing import Optional
import importlib.util

try:
    import speech_recognition as sr
except ImportError:  # pragma: no cover
    sr = None

try:
    import pyttsx3
except ImportError:  # pragma: no cover
    pyttsx3 = None

HAS_PYAUDIO = importlib.util.find_spec("pyaudio") is not None


class SpeechManager:
    def __init__(self, logger=None):
        self.logger = logger
        self.recognizer = None
        self.engine = None
        self._initialize_speech()

    def _initialize_speech(self):
        if sr is not None and HAS_PYAUDIO:
            try:
                self.recognizer = sr.Recognizer()
            except Exception as exc:
                self._log(f"Speech recognition init warning: {exc}")
        elif not HAS_PYAUDIO:
            self._log("PyAudio is not available for this Python interpreter.")
            self._log(f"Install it with: {sys.executable} -m pip install pyaudio")

        if pyttsx3 is not None:
            try:
                self.engine = pyttsx3.init()
                self.engine.setProperty("rate", 160)
            except Exception as exc:
                self._log(f"Text-to-speech init warning: {exc}")

    def _log(self, message: str) -> None:
        if self.logger is not None:
            self.logger(message)
        else:
            print(message)

    def speak(self, text: str) -> None:
        if not text:
            return
        self._log(f"Assistant: {text}")
        if self.engine is not None:
            try:
                self.engine.say(text)
                self.engine.runAndWait()
                return
            except Exception as exc:
                self._log(f"Text-to-speech error: {exc}")
        print(f"Assistant: {text}")

    def listen_once(self) -> Optional[str]:
        if sr is None or not HAS_PYAUDIO:
            text = input("Type a command (press Enter to skip): ").strip()
            return text.lower() if text else None

        if self.recognizer is None:
            self._log("Speech recognition is not available in this environment.")
            return None

        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.4)
                self.speak("Listening...")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            return None
        except OSError as exc:
            self._log(f"Microphone error: {exc}")
            return None
        except Exception as exc:  # pragma: no cover
            self._log(f"Listen error: {exc}")
            return None

        try:
            command = self.recognizer.recognize_google(audio)
            self._log(f"You said: {command}")
            return command.lower()
        except sr.UnknownValueError:
            self.speak("Sorry, I did not catch that.")
            return None
        except sr.RequestError as exc:
            self._log(f"Speech recognition service error: {exc}")
            return None
