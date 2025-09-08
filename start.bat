@echo off
echo Starting AI Storyteller...

:: Start the Flask backend
start cmd /k "cd /d %~dp0 && .venv\Scripts\python.exe app.py"

:: Wait for a moment to let the server start
timeout /t 2 /nobreak

:: Open the index.html in the default browser
start "" "%~dp0index.html"

echo Application started! You can close this window.
