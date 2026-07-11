import datetime
import os
import platform
import subprocess
import webbrowser
from pathlib import Path

try:
    import pyautogui as pg
except ImportError:  # pragma: no cover
    pg = None


class ActionExecutor:
    def __init__(self, speech_manager=None):
        self.speech_manager = speech_manager
        self.notes_path = Path(__file__).resolve().parent / "notes.txt"

    def greet(self, text: str) -> str:
        return "Hello! I am your desktop assistant. Try saying open notepad, what time is it, search python, or take screenshot."

    def tell_time(self, text: str) -> str:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    def tell_date(self, text: str) -> str:
        today = datetime.datetime.now().strftime("%A, %B %d, %Y")
        return f"Today is {today}."

    def open_app(self, app_name: str) -> str:
        app_name = (app_name or "").strip().lower()
        if app_name in {"notepad", "notebook"}:
            target = r"C:\Windows\System32\notepad.exe"
        elif app_name == "calculator":
            target = r"C:\Windows\System32\calc.exe"
        elif app_name in {"paint", "mspaint"}:
            target = r"C:\Windows\System32\mspaint.exe"
        elif app_name in {"vscode", "visual studio code", "code"}:
            target = r"C:\Users\legen\AppData\Local\Programs\Microsoft VS Code\Code.exe"
        else:
            return f"I cannot open {app_name} yet."

        if platform.system() == "Windows" and os.path.exists(target):
            os.startfile(target)
            return f"Opening {app_name}."

        if platform.system() != "Windows":
            subprocess.Popen([target])
            return f"Opening {app_name}."

        return f"I could not find {app_name}."

    def open_website(self, site_name: str) -> str:
        site_name = (site_name or "").strip().lower()
        mapping = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://github.com",
        }
        if site_name in mapping:
            webbrowser.open(mapping[site_name])
            return f"Opening {site_name}."
        return f"I do not know the website {site_name}."

    def search_web(self, query: str) -> str:
        query = (query or "").strip()
        if not query:
            return "Please tell me what to search for."
        url = "https://www.google.com/search?q=" + query.replace(" ", "+")
        webbrowser.open(url)
        return f"Searching for {query}."

    def take_screenshot(self, text: str) -> str:
        if pg is None:
            return "PyAutoGUI is not installed; screenshot feature is unavailable."
        screenshot_path = Path(__file__).resolve().parent / "screenshot.png"
        try:
            pg.screenshot(str(screenshot_path))
            return f"Screenshot saved to {screenshot_path.name}."
        except Exception as exc:
            return f"Screenshot failed: {exc}"

    def create_note(self, text: str) -> str:
        note_text = text.replace("write", "", 1).replace("note", "", 1).strip()
        if not note_text:
            return "Please tell me what to save in the note."
        with self.notes_path.open("a", encoding="utf-8") as handle:
            handle.write(note_text + "\n")
        return f"Saved note to {self.notes_path.name}."

    def close_assistant(self, text: str) -> str:
        return "Goodbye!"

    def unknown(self) -> str:
        return "I can help with time, date, opening apps, searching the web, taking screenshots, and creating notes."
