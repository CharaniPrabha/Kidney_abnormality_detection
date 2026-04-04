@echo off
echo ============================================
echo Kidney Stone Detection - Demo Setup
echo ============================================
echo.

echo Starting FastAPI Backend...
start cmd /k "cd backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak > nul

echo.
echo Starting Streamlit Frontend...
start cmd /k "streamlit run streamlit_app.py --server.port 8501"

echo.
echo ============================================
echo Services Starting...
echo ============================================
echo Backend API: http://localhost:8000
echo Streamlit Demo: http://localhost:8501
echo API Docs: http://localhost:8000/docs
echo ============================================
echo.
echo Press any key to exit this window...
pause > nul
