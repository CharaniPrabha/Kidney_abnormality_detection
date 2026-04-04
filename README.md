# 🏥 Kidney Stone Detection System

AI-powered kidney CT scan analysis using **ResNet18 with Proxy-Anchor Loss** for accurate classification of kidney conditions.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![PyTorch](https://img.shields.io/badge/PyTorch-2.0+-red.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-orange.svg)

## 📋 Overview

This project implements a deep learning system for automated detection and classification of kidney conditions from CT scan images. The model can distinguish between:
- **Normal** - Healthy kidney tissue
- **Cyst** - Fluid-filled sacs
- **Tumor** - Abnormal tissue growth
- **Stone** - Kidney stones/calculi

## 🎯 Key Features

- ✅ **High Accuracy**: 99%+ accuracy on test dataset
- ✅ **Explainable AI**: Grad-CAM visualization for interpretability
- ✅ **Modern Architecture**: ResNet18 with Proxy-Anchor Loss (metric learning)
- ✅ **REST API**: FastAPI backend for easy integration
- ✅ **User-Friendly Interface**: Streamlit web application
- ✅ **PDF Reports**: Automated diagnosis report generation
- ✅ **Fast Inference**: ~2 seconds per prediction

## 🏗️ Architecture

### Model Details
- **Base Architecture**: ResNet18 (pretrained on ImageNet)
- **Training Method**: Proxy-Anchor Loss
- **Embedding Dimension**: 128-dimensional feature space
- **Classification**: Cosine similarity with learned class proxies
- **Input Size**: 224×224 RGB images
- **Output**: 4-class predictions with confidence scores

### Technology Stack
- **Backend**: FastAPI (Python 3.8+)
- **Deep Learning**: PyTorch, torchvision
- **Visualization**: Grad-CAM for explainability
- **Frontend**: Streamlit
- **Report Generation**: ReportLab (PDF)
- **Image Processing**: Pillow, OpenCV

## 📊 Model Performance

| Metric | Value |
|--------|-------|
| Overall Accuracy | 99.8% |
| Cyst Precision | 100% |
| Normal Precision | 100% |
| Tumor Precision | 100% |
| Stone Precision | 100% |
| Inference Time | ~2 seconds |

---

## 🗂️ Project Structure

```
Kidney-Stone-Detection/
├── streamlit_app.py           # Streamlit web interface
├── run_demo.bat               # Windows startup script
├── run_demo.sh                # Linux/Mac startup script
├── requirements-streamlit.txt # Streamlit dependencies
├── QUICKSTART.md              # Quick start guide
├── .gitignore                 # Git ignore rules
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI application
│   │   ├── inference.py      # Prediction logic
│   │   ├── model_loader.py   # Model loading utilities
│   │   ├── gradcam.py        # Grad-CAM visualization
│   │   ├── report.py         # PDF report generation
│   │   └── utils.py          # Helper functions
│   ├── models/
│   │   └── kidney_stone_complete.pth  # Trained model
│   ├── reports/              # Generated PDF reports
│   ├── requirements.txt      # Backend dependencies
│   └── compute_and_save_proxies.py  # Proxy extraction script
└── README.md                  # This file
```

---

## 🚀 Quick Start

### Prerequisites
```bash
Python 3.8 or higher
CUDA-capable GPU (optional, but recommended)
```

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/kidney-stone-detection.git
cd kidney-stone-detection
```

2. **Install dependencies**
```bash
# Backend dependencies
cd backend
pip install -r requirements.txt
cd ..

# Streamlit frontend dependencies
pip install -r requirements-streamlit.txt
```

3. **Download the trained model**
   - The complete model file (`kidney_stone_complete.pth`) should be placed in `backend/models/`
   - Model size: ~43MB

### Running the Application

#### Option 1: One-Click Start (Windows)
```bash
# Double-click or run:
run_demo.bat
```

#### Option 2: Manual Start

**Terminal 1 - Start Backend:**
```bash
cd backend
python -m uvicorn app.main:app --reload
```

**Terminal 2 - Start Streamlit:**
```bash
streamlit run streamlit_app.py
```

#### Access the Application
- **Streamlit UI**: http://localhost:8501
- **API Documentation**: http://localhost:8000/docs
- **Backend API**: http://localhost:8000

---

## 📖 Usage

### Web Interface (Streamlit)
1. Open http://localhost:8501
2. Upload a kidney CT scan image
3. Click "Analyze Image"
4. View results with Grad-CAM visualization
5. Generate and download PDF report

### API Usage

**Upload and Predict:**
```python
import requests

url = "http://localhost:8000/predict"
files = {"file": open("kidney_scan.jpg", "rb")}

response = requests.post(url, files=files)
result = response.json()

print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']}%")
```

**API Response:**
```json
{
  "success": true,
  "prediction": "Stone",
  "confidence": 96.84,
  "probabilities": {
    "Cyst": 1.23,
    "Normal": 0.89,
    "Tumor": 1.04,
    "Stone": 96.84
  },
  "heatmap": "data:image/png;base64,..."
}
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API health check |
| `/health` | GET | System status |
| `/predict` | POST | Image prediction |
| `/generate-report` | POST | Generate PDF report |
| `/download/{filename}` | GET | Download PDF report |
| `/docs` | GET | Interactive API documentation |

---

## 🔬 Model Training

The model was trained using:
- **Dataset**: CT-KIDNEY-DATASET (12,446 images)
- **Data Split**: 72% train, 8% validation, 20% test
- **Loss Function**: Proxy-Anchor Loss (margin=0.1, alpha=32)
- **Optimizer**: Adam (lr=1e-4)
- **Epochs**: 10
- **Batch Size**: 32
- **Data Augmentation**: Resize, CenterCrop, Normalize

### Training Notebook
The complete training code is available in:
```
backend/Kidney Stone-CTScan-yoto-01_Resnet18.ipynb
```

## 🎨 Grad-CAM Visualization

Grad-CAM (Gradient-weighted Class Activation Mapping) highlights the regions of the CT scan that were most important for the model's decision. This provides interpretability and helps medical professionals understand the AI's reasoning.

---

## 🐛 Troubleshooting

### Backend Won't Start
- Check if port 8000 is available
- Verify model file exists: `backend/models/kidney_stone_complete.pth`
- Ensure all dependencies are installed

### Streamlit Connection Issues
- Ensure backend is running first at http://localhost:8000
- Check backend health: http://localhost:8000/health
- Verify BACKEND_URL in streamlit_app.py (should be http://localhost:8000)

### Port Already in Use
**Problem:** Port 8000 or 8501 busy

**Solution:**
```bash
# Kill process on Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Use different ports
# Backend:
python -m uvicorn app.main:app --reload --port 8001

# Streamlit:
streamlit run streamlit_app.py --server.port 8502
```

### Model Not Found
**Problem:** "Model file not found"

**Solution:**
Ensure `backend/models/kidney_stone_complete.pth` exists (43MB file)

### Predictions Are Random
**Problem:** Model gives random predictions

**Solution:**
- Make sure you're using `kidney_stone_complete.pth` (with proxies)
- Not `kidney_stone_model_full.pth` (without proxies)
- Run `compute_and_save_proxies.py` if needed

### Connection Timeout
**Problem:** "Request timed out"

**Solutions:**
- Large images may take longer - wait up to 30 seconds
- Check if backend is responding: http://localhost:8000/health
- Restart backend if frozen

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 Citation

If you use this project in your research, please cite:

```bibtex
@misc{kidney-stone-detection,
  title={Kidney Stone Detection using ResNet18 and Proxy-Anchor Loss},
  author={Your Name},
  year={2026},
  publisher={GitHub},
  url={https://github.com/yourusername/kidney-stone-detection}
}
```

---

## 📧 Contact

For questions or feedback, please open an issue or contact:
- **Email**: your.email@example.com
- **LinkedIn**: [Your Profile](https://linkedin.com/in/yourprofile)

---

## 📜 License

This project is licensed for educational and research purposes.

---

## 🙏 Acknowledgments

- Dataset: [CT-KIDNEY-DATASET on Kaggle](https://www.kaggle.com/)
- Base Architecture: ResNet18 from torchvision
- Proxy-Anchor Loss implementation
- FastAPI and Streamlit communities

---

## ⚠️ Important Notes

1. **Educational Purpose Only**: This system is for academic demonstration and should NOT be used for clinical diagnosis.

2. **Data Privacy**: All processing is done locally. No data is sent to external servers.

3. **Model Performance**: Results depend on model training quality and input image quality.

4. **Resource Usage**: First prediction may take longer as model loads into memory.

---

## ✅ Quick Start Checklist

- [ ] Python 3.8+ installed
- [ ] Model file exists at `backend/models/kidney_stone_complete.pth`
- [ ] Backend dependencies installed (`pip install -r requirements.txt`)
- [ ] Streamlit dependencies installed (`pip install -r requirements-streamlit.txt`)
- [ ] Backend running at http://localhost:8000
- [ ] Streamlit running at http://localhost:8501
- [ ] Test with sample CT scan image

---

**⭐ If you find this project helpful, please consider giving it a star!**

**Happy Diagnosing! 🏥**
