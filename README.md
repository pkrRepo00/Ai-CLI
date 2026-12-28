# AI CLI

A Python experiment in translating a request into a single shell command with Gemini. Each platform has its own launch script and blocklist. All three share the same [review loop](assistant.py).

**Use a disposable, unprivileged environment.** The shell runs with your permissions. A blocklist can miss dangerous commands. Approval is a human decision, not a sandbox. Do not include secrets in requests or run commands you cannot explain.

## Try it

From this directory with Python 3.12, create a virtual environment with `python -m venv .venv`. Activate it with `source .venv/bin/activate` or `.venv\Scripts\Activate.ps1` in PowerShell.

1. Run `python -m pip install -r requirements.txt`.
2. Copy `.env.example` to `.env`. Set `GEMINI_API_KEY` and select a `GEMINI_MODEL` available to your account. The legacy SDK and fallback model (`gemini-pro`) may require migration.
3. Run `python Gemini_Agent_Windows.py`, `python Gemini_Agent_Linux.py` or `python Gemini_Agent_MacOS.py` in an interactive terminal.

Try asking “Print the current directory”. Read the proposal and press Enter to skip it. Only the exact word `RUN` authorizes execution. Type `exit` at the request prompt to quit.

## Verify offline

Run `python -m unittest -v` without API credentials. Tests mock shell execution and cover rejected responses, platform rules, consent and timeouts. The 30-second shell timeout does not guarantee that descendants stop. The tool is intended for short, non-interactive commands.

[License](LICENSE)
