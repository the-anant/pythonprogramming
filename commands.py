import re
from actions import ActionExecutor


class CommandRouter:
    def __init__(self, executor: ActionExecutor):
        self.executor = executor
        self.rules = []
        self._register_rules()

    def register(self, pattern: str, handler):
        self.rules.append((pattern, handler))

    def _register_rules(self):
        self.register(r"\b(hello|hi|hey|wake up)\b", self.executor.greet)
        self.register(r"\b(what time|time|current time)\b", self.executor.tell_time)
        self.register(r"\b(what date|date|today)\b", self.executor.tell_date)
        self.register(r"\b(open|launch)\s+(notepad|calculator|paint|mspaint|vscode|visual studio code|code|browser|chrome)\b", self._open_command)
        self.register(r"\b(open|launch)\s+(google|youtube|github)\b", self._website_command)
        self.register(r"\bsearch\b", self._search_command)
        self.register(r"\b(screenshot|take screenshot)\b", self.executor.take_screenshot)
        self.register(r"\b(note|write)\b", self._note_command)
        self.register(r"\b(exit|stop|quit|close)\b", self.executor.close_assistant)

    def handle(self, text: str) -> str:
        normalized = (text or "").strip().lower()
        if not normalized:
            return ""

        for pattern, handler in self.rules:
            if re.search(pattern, normalized, re.I):
                return handler(normalized)
        return self.executor.unknown()

    def _open_command(self, text: str) -> str:
        match = re.search(r"\b(open|launch)\s+([a-zA-Z0-9\s]+)", text, re.I)
        if not match:
            return "Please specify what to open."
        app_name = match.group(2).strip().lower()
        return self.executor.open_app(app_name)

    def _website_command(self, text: str) -> str:
        match = re.search(r"\b(open|launch)\s+([a-zA-Z0-9\s]+)", text, re.I)
        if not match:
            return "Please specify which website to open."
        site_name = match.group(2).strip().lower()
        return self.executor.open_website(site_name)

    def _search_command(self, text: str) -> str:
        query = text.replace("search", "", 1).strip()
        return self.executor.search_web(query)

    def _note_command(self, text: str) -> str:
        return self.executor.create_note(text)
