# Mr.A Agent — Install (all platforms)

Requirement: **Python 3.10+**. Core uses only the standard library —
no pip install needed. Then open http://127.0.0.1:8765

## Windows (laptop/desktop/tablet)
```powershell
winget install Python.Python.3.12   # if Python is missing
.\start.ps1        # or: py agent.py   (or double-click start.bat)
```
Data: `%APPDATA%\MrA Agent`. Shell: PowerShell (cmd fallback).

## macOS
```bash
brew install python@3.12   # if needed
./start.sh                 # or: python3 agent.py
```
Data: `~/Library/Application Support/MrA Agent`. Shell: zsh/bash.

## Linux
```bash
sudo apt install python3   # or dnf/pacman equivalent
./start.sh                 # or: python3 agent.py
```
Data: XDG (`~/.local/share/mr-a-agent`, config `~/.config/...`).

## Android — Termux (any phone brand)
```bash
pkg install python -y
python agent.py
```
Open http://127.0.0.1:8765 in the phone browser. Optional:
`pkg install git llama-cpp termux-api` for local GGUF models,
notifications and wake-lock. Termux:Boot can auto-start it
(Settings > phone/always-on).

## Android tablet / other Android
Use Termux as above, or host on a computer on the same Wi-Fi and
open it from the tablet browser (LAN below).

## LAN / other device
```bash
python agent.py --host 0.0.0.0 --code <your-code>
```
Other device: `http://<this-device-IP>:8765`, enter the code.
Same trusted Wi-Fi only. **Never expose to the public internet**
or a public tunnel — this is a terminal service.

## Docker
```bash
docker compose up -d     # binds 127.0.0.1:8765 only
```
Set `MR_A_ACCESS_CODE` in `docker-compose.yml` before any
non-localhost exposure; the server refuses LAN hosting without a
code (auto-generates one and prints it).

## Portable mode / updates
If `config.json` sits beside `agent.py`, data stays beside the
program (portable). Updating = extract the new zip over the old
folder; config/history/keys/memory/models are preserved.
`MR_A_PORTABLE=1` forces portable mode; `MR_A_HOME=<dir>` puts
data anywhere you choose.

## Check your platform
```bash
python agent.py --platform   # OS, shell, folders, engines (JSON)
python agent.py --health     # health report
python agent.py --selftest   # compile + boot test
```
