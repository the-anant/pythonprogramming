# Voice Command Desktop Assistant

This project is a complete Python desktop voice assistant with:
- speech-to-text input
- text-to-speech replies
- command routing for common actions
- GUI with start and stop controls

## File structure
- main.py: entry point
- speech.py: microphone listening and speech output
- commands.py: regex-based command router
- actions.py: action handlers for opening apps, searching the web, taking screenshots, and notes
- GUI.py: Tkinter-based desktop interface

## Setup
1. Create a virtual environment:
   - python -m venv .venv
   - .venv\Scripts\activate
2. Install dependencies:
   - pip install -r requirement.txt
3. Run the assistant:
   - python main.py

## Example commands
- hello
- what time is it
- what date is it
- open notepad
- open calculator
- search python tutorials
- take screenshot
- write my note
- exit
