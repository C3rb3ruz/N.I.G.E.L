# N.I.G.E.L

N.I.G.E.L. is a Windows desktop voice assistant written in Python. It supports speech recognition and typed-command fallback, plus commands for opening applications, searching the web, reporting weather, reading news, and sending messages.

## Setup

1. Use Python 3.11 or newer on Windows.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and fill in the local values.
5. Run the assistant:

   ```powershell
   python main.py
   ```

## Voice commands

- "Open Notepad"
- "Open Discord"
- "Open command prompt"
- "Open camera"
- "Open calculator"
- "What is my IP address?"
- "Wikipedia"
- "YouTube"
- "Search on Google"
- "Send a WhatsApp message"
- "Send an email"
- "Tell me a joke"
- "Give me advice"
- "Show trending movies"
- "Read the news"
- "What's the weather?"
- "Exit"

## Environment variables

See `.env.example` for required and optional settings. Never commit `.env` or real API keys.
