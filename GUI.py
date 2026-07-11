import threading
import tkinter as tk
from tkinter import scrolledtext, ttk

from commands import CommandRouter
from actions import ActionExecutor
from speech import SpeechManager


class AssistantGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Voice Command Desktop Assistant")
        self.root.geometry("760x480")
        self.root.configure(bg="#f0f2f5")

        self.running = False
        self.thread = None

        self.speech_manager = SpeechManager(logger=self.log)
        self.executor = ActionExecutor(speech_manager=self.speech_manager)
        self.router = CommandRouter(self.executor)

        self._build_ui()
        self.log("Assistant ready. Click Start to begin listening.")

    def _build_ui(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        top_frame = tk.Frame(self.root, bg="#f0f2f5")
        top_frame.pack(fill="x", padx=18, pady=(16, 10))

        title_label = tk.Label(top_frame, text="Voice Assistant", font=("Segoe UI", 18, "bold"), bg="#f0f2f5")
        title_label.pack(anchor="w")

        subtitle = tk.Label(top_frame, text="Start listening and speak commands such as open notepad or what time is it.", font=("Segoe UI", 10), bg="#f0f2f5")
        subtitle.pack(anchor="w")

        button_frame = tk.Frame(self.root, bg="#f0f2f5")
        button_frame.pack(fill="x", padx=18, pady=8)

        self.start_button = ttk.Button(button_frame, text="Start Assistant", command=self.start_assistant)
        self.start_button.pack(side="left", padx=(0, 8))

        self.stop_button = ttk.Button(button_frame, text="Stop Assistant", command=self.stop_assistant)
        self.stop_button.pack(side="left")

        self.status_var = tk.StringVar(value="Idle")
        status_label = tk.Label(button_frame, textvariable=self.status_var, font=("Segoe UI", 10, "bold"), bg="#f0f2f5")
        status_label.pack(side="left", padx=(16, 0))

        self.log_box = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, height=18, font=("Consolas", 10))
        self.log_box.pack(fill="both", expand=True, padx=18, pady=(6, 18))
        self.log_box.configure(state="disabled")

    def log(self, message: str):
        def _append() -> None:
            self.log_box.configure(state="normal")
            self.log_box.insert(tk.END, message + "\n")
            self.log_box.see(tk.END)
            self.log_box.configure(state="disabled")
            self.root.update_idletasks()

        self.root.after(0, _append)

    def start_assistant(self):
        if self.running:
            return
        self.running = True
        self.root.after(0, lambda: self.status_var.set("Listening"))
        self.thread = threading.Thread(target=self._assistant_loop, daemon=True)
        self.thread.start()
        self.log("Assistant started.")

    def stop_assistant(self):
        self.running = False
        self.root.after(0, lambda: self.status_var.set("Stopped"))
        self.log("Assistant stopped.")

    def _assistant_loop(self):
        while self.running:
            command = self.speech_manager.listen_once()
            if not command:
                continue

            self.log(f"You said: {command}")
            response = self.router.handle(command)
            self.log(f"Assistant: {response}")
            self.speech_manager.speak(response)

            if "goodbye" in response.lower():
                self.stop_assistant()
                break


if __name__ == "__main__":
    app = AssistantGUI()
    app.root.mainloop()
