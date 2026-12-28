"""Start the Linux assistant."""

from assistant import main

BLOCKED_COMMANDS = (
    'rm -rf /',
    'shutdown',
    'reboot',
    'mkfs.ext4',
    'dd if=/dev/zero',
    'curl -O malware.sh',
    'wget http',
    'chmod 777',
    'chown root',
    'rm -rf *',
    'dd if=/dev/zero of=/dev/sda',
    'poweroff',
)

if __name__ == "__main__":
    main("Linux", BLOCKED_COMMANDS)
