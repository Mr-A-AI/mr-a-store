@echo off
cd /d %~dp0
where py >nul 2>nul && (py agent.py --watchdog %*) || (python agent.py --watchdog %*)
pause
