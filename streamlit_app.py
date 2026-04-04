"""
Kidney Stone Detection - Streamlit Frontend
Connects to FastAPI backend for predictions
"""

import streamlit as st
import requests
from PIL import Image
import io
import base64
from pathlib import Path
import time

# Configuration
BACKEND_URL = "http://localhost:8000"
UPLOAD_FOLDER = Path("uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)

# Page configuration
st.set_page_config(
    page_title="Kidney Stone Detection",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .prediction-box {
        padding: 2rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        text-align: center;
        margin: 1rem 0;
    }
    .prediction-label {
        font-size: 1.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    .confidence-box {
        padding: 1rem;
        border-radius: 8px;
        background-color: #f0f2f6;
        margin: 1rem 0;
    }
    .metric-card {
        padding: 1rem;
        border-radius: 8px;
        background-color: #ffffff;
        border: 1px solid #e0e0e0;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Helper functions
def check_backend_health():
    """Check if backend is running"""
    try:
        response = requests.get(f"{BACKEND_URL}/health", timeout=2)
        return response.status_code == 200
    except:
        return False

def image_to_base64(image):
    """Convert PIL Image to base64 string"""
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"

def predict_image(image_file):
    """Send image to backend for prediction"""
    try:
        files = {"file": ("image.jpg", image_file, "image/jpeg")}
        response = requests.post(f"{BACKEND_URL}/predict", files=files, timeout=30)

        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.Timeout:
        st.error("Request timed out. Please try again.")
        return None
    except Exception as e:
        st.error(f"Error connecting to backend: {str(e)}")
        return None

def generate_report(prediction_data, original_image_b64, heatmap_b64):
    """Request PDF report generation from backend"""
    try:
        payload = {
            "prediction": prediction_data["prediction"],
            "confidence": prediction_data["confidence"],
            "heatmap": heatmap_b64,
            "original_image": original_image_b64
        }

        response = requests.post(f"{BACKEND_URL}/generate-report", json=payload, timeout=30)

        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Report generation failed: {response.text}")
            return None
    except Exception as e:
        st.error(f"Error generating report: {str(e)}")
        return None

def download_report(report_filename):
    """Download PDF report from backend"""
    try:
        response = requests.get(f"{BACKEND_URL}/download/{report_filename}", timeout=30)

        if response.status_code == 200:
            return response.content
        else:
            st.error("Failed to download report")
            return None
    except Exception as e:
        st.error(f"Error downloading report: {str(e)}")
        return None

# Main app
def main():
    # Header
    st.markdown('<div class="main-header">🏥 Kidney Stone Detection System</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">AI-Powered CT Scan Analysis using ResNet18 with Proxy-Anchor Loss</div>', unsafe_allow_html=True)

    # Check backend status
    with st.sidebar:
        st.header("System Status")
        backend_status = check_backend_health()

        if backend_status:
            st.success("✅ Backend Connected")
        else:
            st.error("❌ Backend Offline")
            st.warning("Please start the FastAPI backend server:\n```bash\ncd backend\npython -m uvicorn app.main:app --reload\n```")

        st.divider()

        st.header("About")
        st.info("""
        **Model Information:**
        - Architecture: ResNet18
        - Training Method: Proxy-Anchor Loss
        - Embedding Dimension: 128
        - Classes: 4 (Cyst, Normal, Tumor, Stone)
        - Visualization: Grad-CAM
        """)

        st.divider()

        st.header("Instructions")
        st.markdown("""
        1. Upload a kidney CT scan image
        2. Wait for analysis
        3. View prediction results
        4. Download detailed report
        """)

    # Main content area
    if not backend_status:
        st.error("⚠️ Cannot proceed without backend connection. Please start the FastAPI server.")
        return

    # File uploader
    st.header("📤 Upload CT Scan Image")
    uploaded_file = st.file_uploader(
        "Choose a kidney CT scan image...",
        type=["png", "jpg", "jpeg", "bmp", "tiff"],
        help="Supported formats: PNG, JPG, JPEG, BMP, TIFF"
    )

    if uploaded_file is not None:
        # Create two columns
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📷 Original Image")
            image = Image.open(uploaded_file)
            st.image(image, use_column_width=True)

            # Image info
            st.caption(f"**Filename:** {uploaded_file.name}")
            st.caption(f"**Size:** {image.size[0]} x {image.size[1]} pixels")
            st.caption(f"**Mode:** {image.mode}")

        # Analyze button
        if st.button("🔍 Analyze Image", type="primary"):
            with st.spinner("Analyzing image... Please wait..."):
                # Reset file pointer
                uploaded_file.seek(0)

                # Get prediction
                result = predict_image(uploaded_file)

                if result and result.get("success"):
                    # Store result in session state
                    st.session_state["prediction_result"] = result
                    st.session_state["original_image_b64"] = image_to_base64(image)
                    st.rerun()

    # Display results if available
    if "prediction_result" in st.session_state:
        result = st.session_state["prediction_result"]

        st.divider()
        st.header("📊 Analysis Results")

        # Prediction result box
        prediction = result["prediction"]
        confidence = result["confidence"]

        # Color coding based on prediction
        color_map = {
            "Normal": "#28a745",
            "Cyst": "#ffc107",
            "Tumor": "#dc3545",
            "Stone": "#fd7e14",
        }

        pred_color = color_map.get(prediction, "#667eea")

        st.markdown(f"""
        <div class="prediction-box" style="background: linear-gradient(135deg, {pred_color} 0%, {pred_color}dd 100%);">
            <div class="prediction-label">Diagnosis: {prediction}</div>
            <div style="font-size: 2rem; font-weight: bold;">{confidence}% Confidence</div>
        </div>
        """, unsafe_allow_html=True)

        # Metrics in columns
        st.subheader("📈 Class Probabilities")
        prob_cols = st.columns(4)
        probabilities = result["probabilities"]

        for i, (class_name, prob) in enumerate(probabilities.items()):
            with prob_cols[i]:
                st.metric(
                    label=class_name,
                    value=f"{prob:.2f}%",
                    delta=None
                )

        # Grad-CAM visualization
        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📷 Original Image")
            if uploaded_file:
                st.image(image, use_column_width=True)

        with col2:
            st.subheader("🔥 Grad-CAM Heatmap")
            if result.get("heatmap"):
                # Decode base64 heatmap
                heatmap_data = result["heatmap"]
                if "," in heatmap_data:
                    heatmap_data = heatmap_data.split(",")[1]

                heatmap_bytes = base64.b64decode(heatmap_data)
                heatmap_image = Image.open(io.BytesIO(heatmap_bytes))
                st.image(heatmap_image, use_column_width=True)

                st.info("🔍 **Grad-CAM** highlights regions that influenced the model's decision")

        # Report generation
        st.divider()
        st.subheader("📄 Generate Detailed Report")

        col1, col2, col3 = st.columns([2, 1, 1])

        with col1:
            st.info("Generate a comprehensive PDF report with diagnosis details and visualizations")

        with col2:
            if st.button("📥 Generate Report"):
                with st.spinner("Generating PDF report..."):
                    report_result = generate_report(
                        result,
                        st.session_state["original_image_b64"],
                        result["heatmap"]
                    )

                    if report_result and report_result.get("success"):
                        st.session_state["report_filename"] = report_result["report_filename"]
                        st.success("✅ Report generated successfully!")
                        st.rerun()

        with col3:
            if "report_filename" in st.session_state:
                report_pdf = download_report(st.session_state["report_filename"])

                if report_pdf:
                    st.download_button(
                        label="💾 Download PDF",
                        data=report_pdf,
                        file_name=st.session_state["report_filename"],
                        mime="application/pdf"
                    )

        # Clear results button
        if st.button("🔄 Analyze Another Image"):
            # Clear session state
            for key in ["prediction_result", "original_image_b64", "report_filename"]:
                if key in st.session_state:
                    del st.session_state[key]
            st.rerun()

if __name__ == "__main__":
    main()
