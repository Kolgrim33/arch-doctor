# arch-doctor

A simple, read-only system health checker for Arch Linux.

## Install (dev mode)

```bash
git clone <your-fork-url>
cd arch-doctor
pip install --break-system-packages -e .
```

## Usage

```bash
arch-doctor
```

## Checks (v0.1)

- Internet connectivity
- Orphan packages
- Package cache size
- Failed systemd services
- Disk space usage

## Roadmap

- `arch-doctor fix` — interactive safe remediation
- `arch-doctor explain <topic>` — plain-language explanations
- Journal size, pending reboot, time sync checks
- AUR packaging
=======
Doctor for Arch Linux
 d81838d29b012718acaf2e3fc0233348dd49457a
