setlocal
set "ROOT=%~dp0"

REM admin-frontend
start "admin-frontend" /d "%ROOT%admin-frontend" cmd /k "powershell -NoExit -ExecutionPolicy Bypass -File start.ps1"

REM user-frontend
start "user-frontend" /d "%ROOT%user-frontend" cmd /k "powershell -NoExit -ExecutionPolicy Bypass -File start.ps1"
