"""Start the Windows assistant."""

from assistant import main

BLOCKED_COMMANDS = (
    'del /Q C:\\*',
    'rmdir /S /Q C:\\',
    'shutdown -s',
    'shutdown -r',
    'format C:',
    'rm -rf /',
    'curl -O malware.exe',
    'wget http',
    'start malware.exe',
    'diskpart',
    'bcdedit',
    'taskkill /F /IM',
    'net stop',
    'net user',
    'reg delete',
)

if __name__ == "__main__":
    main("Windows", BLOCKED_COMMANDS)
