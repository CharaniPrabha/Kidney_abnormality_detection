#!/bin/bash

echo "============================================"
echo "Kidney Stone Detection - Demo Setup"
echo "============================================"
echo ""

echo "Starting FastAPI Backend..."
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!
cd ..

sleep 3

echo ""
echo "Starting Streamlit Frontend..."
streamlit run streamlit_app.py --server.port 8501 &
STREAMLIT_PID=$!

echo ""
echo "============================================"
echo "Services Started!"
echo "============================================"
echo "Backend API: http://localhost:8000"
echo "Streamlit Demo: http://localhost:8501"
echo "API Docs: http://localhost:8000/docs"
echo "============================================"
echo ""
echo "Press Ctrl+C to stop all services"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $STREAMLIT_PID; exit" INT
wait
