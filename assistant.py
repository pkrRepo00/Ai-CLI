"""Interactive review for one proposed shell command at a time."""

import os
import subprocess
import sys


def review(command: str, blocked: tuple[str, ...]) -> str:
    # Reject terminal control characters and multi-line responses before display.
    if not command.strip() or not command.isprintable() or "`" in command:
        return "Expected one plain command."
    if any(term.casefold() in command.casefold() for term in blocked):
        return "Command blocked by platform policy."

    print(f"Proposed command: {command}")
    if input("Run in your shell? Type RUN to approve: ") != "RUN":
        return "Skipped."
    try:
        result = subprocess.run(
            command, shell=True, capture_output=True, text=True, timeout=30,
            errors="replace", stdin=subprocess.DEVNULL,
            env={k: v for k, v in os.environ.items() if k != "GEMINI_API_KEY"},
        )
    except subprocess.TimeoutExpired:
        return "Shell timed out. Check for remaining child processes."
    except OSError as exc:
        return f"Could not launch shell: {exc}"
    return f"Exit {result.returncode}\n{result.stdout}{result.stderr}"


def main(platform: str, blocked: tuple[str, ...]) -> None:
    if not sys.stdin.isatty():
        raise SystemExit("Interactive terminal required.")
    from dotenv import load_dotenv
    import google.generativeai as genai

    load_dotenv()
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        raise SystemExit("Set GEMINI_API_KEY in your environment or .env file.")
    genai.configure(api_key=key)
    model = genai.GenerativeModel(os.getenv("GEMINI_MODEL") or "gemini-pro")
    print("Review each command carefully. Type exit to quit.")
    try:
        while True:
            request = input("Request: ").strip()
            if request.lower() in {"exit", "quit"}:
                return
            if not request:
                continue
            try:
                response = model.generate_content(
                    f"Return one plain {platform} shell command without Markdown for: {request}",
                    request_options={"timeout": 30},
                )
                proposal = (response.text or "").strip()
            except Exception as exc:
                # SDK error messages may contain request details.
                print(f"Generation failed ({type(exc).__name__}). Check model and key.")
                continue
            print(review(proposal, blocked))
    except (EOFError, KeyboardInterrupt):
        print("\nStopped.")
