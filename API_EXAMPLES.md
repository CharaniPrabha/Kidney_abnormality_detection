# 📊 Example API Response

## Successful Prediction Response

### Request
```http
POST http://localhost:8000/predict
Content-Type: multipart/form-data

file: kidney_scan.jpg
```

### Response (200 OK)
```json
{
  "success": true,
  "prediction": "Stone",
  "confidence": 95.23,
  "probabilities": {
    "Cyst": 1.2,
    "Normal": 2.5,
    "Tumor": 1.05,
    "Stone": 95.23
  },
  "heatmap": "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAA...(truncated)",
  "report_url": "/download/kidney_diagnosis_stone_20260325_143022.pdf",
  "report_filename": "kidney_diagnosis_stone_20260325_143022.pdf"
}
```

---

## Example Responses for Different Classes

### 1. Normal Kidney
```json
{
  "success": true,
  "prediction": "Normal",
  "confidence": 98.45,
  "probabilities": {
    "Cyst": 0.5,
    "Normal": 98.45,
    "Tumor": 0.8,
    "Stone": 0.25
  },
  "heatmap": "data:image/png;base64,...",
  "report_url": "/download/kidney_diagnosis_normal_20260325_143100.pdf",
  "report_filename": "kidney_diagnosis_normal_20260325_143100.pdf"
}
```

### 2. Kidney Cyst
```json
{
  "success": true,
  "prediction": "Cyst",
  "confidence": 92.15,
  "probabilities": {
    "Cyst": 92.15,
    "Normal": 3.2,
    "Tumor": 2.5,
    "Stone": 2.15
  },
  "heatmap": "data:image/png;base64,...",
  "report_url": "/download/kidney_diagnosis_cyst_20260325_143200.pdf",
  "report_filename": "kidney_diagnosis_cyst_20260325_143200.pdf"
}
```

### 3. Kidney Tumor
```json
{
  "success": true,
  "prediction": "Tumor",
  "confidence": 89.67,
  "probabilities": {
    "Cyst": 4.5,
    "Normal": 1.8,
    "Tumor": 89.67,
    "Stone": 4.03
  },
  "heatmap": "data:image/png;base64,...",
  "report_url": "/download/kidney_diagnosis_tumor_20260325_143300.pdf",
  "report_filename": "kidney_diagnosis_tumor_20260325_143300.pdf"
}
```

### 4. Kidney Stone
```json
{
  "success": true,
  "prediction": "Stone",
  "confidence": 95.23,
  "probabilities": {
    "Cyst": 1.2,
    "Normal": 2.5,
    "Tumor": 1.05,
    "Stone": 95.23
  },
  "heatmap": "data:image/png;base64,...",
  "report_url": "/download/kidney_diagnosis_stone_20260325_143400.pdf",
  "report_filename": "kidney_diagnosis_stone_20260325_143400.pdf"
}
```

---

## Error Responses

### Invalid File Type (400 Bad Request)
```json
{
  "detail": "Invalid file type. Allowed: PNG, JPG, JPEG, BMP, TIFF"
}
```

### No File Uploaded (400 Bad Request)
```json
{
  "detail": "No file uploaded"
}
```

### Empty File (400 Bad Request)
```json
{
  "detail": "Empty file uploaded"
}
```

### Invalid Image File (400 Bad Request)
```json
{
  "detail": "Invalid image file: cannot identify image file"
}
```

### Model Not Loaded (500 Internal Server Error)
```json
{
  "detail": "Internal server error: Model not loaded. Call load_model() first."
}
```

### Prediction Failed (500 Internal Server Error)
```json
{
  "detail": "Internal server error: Prediction failed: <error details>"
}
```

---

## Health Check Response

### Request
```http
GET http://localhost:8000/health
```

### Response (200 OK)
```json
{
  "status": "healthy",
  "model_loaded": true,
  "inference_ready": true,
  "gradcam_ready": true
}
```

---

## Root Endpoint Response

### Request
```http
GET http://localhost:8000/
```

### Response (200 OK)
```json
{
  "message": "Kidney CT Scan Diagnosis API",
  "status": "running",
  "version": "1.0.0",
  "endpoints": {
    "predict": "/predict",
    "download": "/download/{filename}",
    "health": "/health"
  }
}
```

---

## Response Field Descriptions

| Field | Type | Description |
|-------|------|-------------|
| `success` | boolean | Whether prediction was successful |
| `prediction` | string | Predicted class name (Cyst, Normal, Tumor, Stone) |
| `confidence` | float | Confidence score for predicted class (0-100) |
| `probabilities` | object | Probability scores for all classes |
| `probabilities.Cyst` | float | Probability of Cyst class (0-100) |
| `probabilities.Normal` | float | Probability of Normal class (0-100) |
| `probabilities.Tumor` | float | Probability of Tumor class (0-100) |
| `probabilities.Stone` | float | Probability of Stone class (0-100) |
| `heatmap` | string | Base64-encoded Grad-CAM heatmap image |
| `report_url` | string | URL to download PDF report |
| `report_filename` | string | Name of generated PDF report file |

---

## Notes

- All probability values sum to approximately 100%
- The `confidence` field equals the highest probability value
- The `heatmap` field contains a full base64-encoded PNG image with data URI prefix
- Report files are saved in `backend/reports/` directory
- Report filenames follow pattern: `kidney_diagnosis_{class}_{timestamp}.pdf`
- Timestamps are in format: `YYYYMMDD_HHMMSS`

---

## Testing with Python

```python
import requests

# Test prediction
url = "http://localhost:8000/predict"
files = {"file": open("kidney_scan.jpg", "rb")}
response = requests.post(url, files=files)

print(f"Status Code: {response.status_code}")
print(f"Response: {response.json()}")

# Download report
if response.status_code == 200:
    result = response.json()
    report_url = f"http://localhost:8000{result['report_url']}"

    report_response = requests.get(report_url)
    with open("downloaded_report.pdf", "wb") as f:
        f.write(report_response.content)
    print("Report downloaded successfully!")
```

---

## Testing with JavaScript (Axios)

```javascript
const axios = require('axios');
const FormData = require('form-data');
const fs = require('fs');

// Test prediction
const formData = new FormData();
formData.append('file', fs.createReadStream('kidney_scan.jpg'));

axios.post('http://localhost:8000/predict', formData, {
  headers: formData.getHeaders()
})
.then(response => {
  console.log('Status:', response.status);
  console.log('Prediction:', response.data.prediction);
  console.log('Confidence:', response.data.confidence);
  console.log('Report URL:', response.data.report_url);
})
.catch(error => {
  console.error('Error:', error.response?.data || error.message);
});
```

---

## cURL Examples

### Basic Prediction
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@kidney_scan.jpg"
```

### Save Response to File
```bash
curl -X POST "http://localhost:8000/predict" \
  -F "file=@kidney_scan.jpg" \
  -o response.json
```

### Download Report
```bash
curl -X GET "http://localhost:8000/download/kidney_diagnosis_stone_20260325_143022.pdf" \
  -o report.pdf
```

### Health Check
```bash
curl -X GET "http://localhost:8000/health"
```

---

**For more information, see the full API documentation at http://localhost:8000/docs**
