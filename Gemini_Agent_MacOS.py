"""Start the MacOS assistant."""

from assistant import main

BLOCKED_COMMANDS = (
    'rm -rf /',
    'shutdown',
    'reboot',
    'mkfs.ext4',
    'curl -O malware.sh',
    'wget http',
    'chmod 777',
    'chown root',
    'rm -rf *',
    'dd if=/dev/zero of=/dev/sda',
    'poweroff',
    'diskutil eraseDisk',
    'systemsetup -setrestartfreeze',
)

if __name__ == "__main__":
    main("MacOS", BLOCKED_COMMANDS)
