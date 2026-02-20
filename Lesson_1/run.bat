@echo off

chcp 65001 > nul

set GEMINI_API_KEY=...

call ..\.venv\Scripts\activate
python main.py

pause