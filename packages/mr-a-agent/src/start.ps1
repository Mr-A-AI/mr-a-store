# Mr.A Agent launcher (Windows PowerShell)
Set-Location $PSScriptRoot
$py = Get-Command py -ErrorAction SilentlyContinue
if ($py) { & py agent.py --watchdog @args }
else { & python agent.py --watchdog @args }
