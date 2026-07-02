# 🌐 Face Mask Detection Web App - Setup Guide

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Web App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Features

### 🖼️ Single Image Detection
- Upload a single image
- Get real-time predictions
- View confidence scores
- Visual feedback with color-coded results

### 📁 Batch Processing
- Process multiple images at once
- Get comprehensive statistics
- View prediction distribution charts
- Download results summary

### ℹ️ About Section
- Project information
- Model architecture details
- Use cases
- Technology stack

## How to Use

### Single Image Mode
1. Select "Single Image" from the sidebar
2. Click "Upload Image" and choose a JPG or PNG file
3. View the prediction result with:
   - Detection status (✅ Mask / ⚠️ No Mask)
   - Confidence percentage
   - Visual confidence distribution chart

### Batch Mode
1. Select "Batch Processing" from the sidebar
2. Upload multiple images
3. View:
   - Statistics (total, with mask, without mask)
   - Detailed results table
   - Pie chart showing distribution
   - Image gallery with predictions

### About
- View detailed project information
- Check model architecture
- Learn about technologies used
- See potential use cases

## Requirements

- Python 3.7+
- 2GB RAM minimum
- Modern web browser

## File Structure

```
face-mask-detection/
├── app.py                    # Main Streamlit web app
├── requirements.txt          # Python dependencies
├── model/
│   ├── trained_model.h5      # Trained CNN model (optional)
│   └── DL Project 5.ipynb    # Training notebook
├── data/
│   ├── with_mask/            # Training images with masks
│   └── without_mask/         # Training images without masks
└── README.md                 # Project documentation
```

## Keyboard Shortcuts (Streamlit)

- **R** - Rerun the app
- **C** - Clear cache
- **K** - Hide keyboard shortcuts

## Troubleshooting

**Issue**: Model file not found
- **Solution**: Train the model using the notebook first or place `trained_model.h5` in the model folder

**Issue**: Port 8501 already in use
- **Solution**: Use `streamlit run app.py --server.port 8502`

**Issue**: Slow predictions
- **Solution**: Use GPU if available by installing `tensorflow-gpu`

## Deployment

### Deploy to Streamlit Cloud
1. Push your code to GitHub
2. Visit https://share.streamlit.io
3. Authorize and connect your GitHub repo
4. Select the app.py file
5. Click Deploy

### Deploy with Docker
Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD streamlit run app.py --server.port 8501 --server.address 0.0.0.0
```

Then:
```bash
docker build -t face-mask-detection .
docker run -p 8501:8501 face-mask-detection
```

## Performance Tips

1. **Image Quality**: Use high-resolution, clear images
2. **Lighting**: Ensure good lighting in images
3. **Face Visibility**: Make sure the face is clearly visible
4. **Batch Size**: Process 20-50 images at a time for best performance

## Support & Issues

For issues or questions:
1. Check the troubleshooting section
2. Review model training notebook
3. Verify all dependencies are installed correctly
