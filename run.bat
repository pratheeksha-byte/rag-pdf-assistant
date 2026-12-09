@echo off
cd /d "%~dp0"
echo Installing packages (first time takes a few minutes)...
python -m pip install -r requirements.txt
if not defined GEMINI_API_KEY (
  set /p GEMINI_API_KEY=Paste your Gemini API key and press Enter: 
)
echo Starting the app...
python -m streamlit run app.py
pause
