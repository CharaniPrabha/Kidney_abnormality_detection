# Kidney Stone Detection System

AI-powered kidney CT scan analysis using ResNet18 with Proxy-Anchor Loss

## 🚀 Quick Start for Demo

### Option 1: Automated Start (Windows)
```bash
# Double-click run_demo.bat or run:
run_demo.bat
```

### Option 2: Automated Start (Linux/Mac)
```bash
chmod +x run_demo.sh
./run_demo.sh
```

### Option 3: Manual Start

1. **Start Backend (Terminal 1)**
   ```bash
   cd backend
   python -m uvicorn app.main:app --reload
   ```

2. **Start Streamlit (Terminal 2)**
   ```bash
   streamlit run streamlit_app.py
   ```

3. **Access the applications:**
   - Streamlit Demo: http://localhost:8501
   - FastAPI Backend: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## 📦 Installation

### Install Streamlit Dependencies
```bash
pip install -r requirements-streamlit.txt
```

### Install Backend Dependencies (if not already installed)
```bash
cd backend
pip install -r requirements.txt
```

## 🎯 Features

### Streamlit Frontend
- ✅ User-friendly web interface
- ✅ Real-time image upload and analysis
- ✅ Grad-CAM visualization
- ✅ Confidence scores and probabilities
- ✅ PDF report generation
- ✅ Backend health monitoring

### React Frontend (Existing)
- ✅ Modern React UI
- ✅ Full feature set
- Located in `frontend/` directory

### Backend API
- ✅ FastAPI REST API
- ✅ ResNet18 with Proxy-Anchor Loss
- ✅ 4-class classification (Cyst, Normal, Tumor, Stone)
- ✅ Grad-CAM explanations
- ✅ PDF report generation

## 📊 Model Information

- **Architecture:** ResNet18
- **Training Method:** Proxy-Anchor Loss
- **Embedding Dimension:** 128
- **Classes:** Cyst, Normal, Tumor, Stone
- **Visualization:** Grad-CAM

## 🗂️ Project Structure

```
Kidney-Stone Resent18/
├── streamlit_app.py              # Streamlit frontend
├── run_demo.bat                  # Windows startup script
├── run_demo.sh                   # Linux/Mac startup script
├── requirements-streamlit.txt    # Streamlit dependencies
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── inference.py         # Prediction logic
│   │   ├── model_loader.py      # Model loading
│   │   ├── gradcam.py           # Grad-CAM visualization
│   │   └── report.py            # PDF report generation
│   ├── models/
│   │   └── kidney_stone_complete.pth  # Trained model with proxies
│   └── requirements.txt         # Backend dependencies
└── frontend/                     # React frontend (existing)
```

## 🎨 Demo Screenshots

The Streamlit app provides:
1. Image upload interface
2. Real-time prediction results
3. Confidence scores visualization
4. Grad-CAM heatmap overlay
5. PDF report generation
6. System health monitoring

## 🔧 Troubleshooting

### Backend Not Starting
- Check if port 8000 is available
- Verify model file exists: `backend/models/kidney_stone_complete.pth`
- Check backend dependencies are installed

### Streamlit Not Connecting
- Ensure backend is running first
- Verify backend URL in `streamlit_app.py` (default: http://localhost:8000)
- Check firewall settings

### Model Errors
- Ensure you have the complete model with proxies
- Run `backend/compute_and_save_proxies.py` if needed

## 📝 Usage Example

1. Start both services (backend + streamlit)
2. Open http://localhost:8501 in your browser
3. Upload a kidney CT scan image
4. Click "Analyze Image"
5. View results and Grad-CAM visualization
6. Generate and download PDF report

## 🤝 Contributing

This is a Final Year Project for kidney stone detection from CT scans.

## 📄 License

Educational/Research Use
