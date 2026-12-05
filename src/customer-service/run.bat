@echo off
setlocal
cd /d "%~dp0"

call uv sync
if errorlevel 1 exit /b %errorlevel%

uv run python -m atguigu.main
