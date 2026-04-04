# 🚀 Quick Start Guide - Streamlit Demo

## Start the Demo in 3 Easy Steps

### ⚡ Method 1: One-Click Start (Recommended for Windows)

**Double-click `run_demo.bat`** — That's it! Both backend and frontend will start automatically.

---

### 🖥️ Method 2: Manual Start

#### Step 1: Start Backend
```bash
cd backend
python -m uvicorn app.main:app --reload
```
Wait for: `Application startup complete.`

#### Step 2: Start Streamlit (in a new terminal)
```bash
streamlit run streamlit_app.py
```

#### Step 3: Open Browser
- **Streamlit Demo:** http://localhost:8501
- **API Docs:** http://localhost:8000/docs

---

## 📝 How to Use

1. **Upload Image**
   - Click "Browse files" or drag-and-drop
   - Supported: PNG, JPG, JPEG, BMP, TIFF

2. **Analyze**
   - Click "🔍 Analyze Image"
   - Wait for prediction (~2-5 seconds)

3. **View Results**
   - Diagnosis with confidence score
   - Class probabilities for all 4 categories
   - Grad-CAM heatmap visualization

4. **Generate Report** (Optional)
   - Click "📥 Generate Report"
   - Download PDF with full analysis
