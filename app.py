import streamlit as st
import sys
import os

# Add web_app to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'web_app'))

from utils.ui_helpers import setup_page_config, apply_custom_css, create_sidebar
from utils.prediction import MaskDetector
import numpy as np
from PIL import Image
import plotly.graph_objects as go

# Setup
setup_page_config()
apply_custom_css()

# Load model
@st.cache_resource
def load_detector():
    """Load the mask detector model"""
    return MaskDetector(model_path='model/trained_model.h5')

# Initialize detector
detector = load_detector()

# Header
st.markdown('<div class="header-title">😷 Face Mask Detection AI</div>', unsafe_allow_html=True)

# Description
st.markdown("""
<div class="info-box">
    <h3>🤖 About This App</h3>
    <p>This AI-powered application uses a <strong>Convolutional Neural Network (CNN)</strong> to detect whether a person is wearing a face mask in an image.</p>
    <p><strong>Key Features:</strong> Real-time detection • High accuracy • Visual feedback • Batch processing support</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
mode = create_sidebar()

# Main content based on mode
if mode == "Single Image":
    st.title("🖼️ Single Image Detection")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Upload Image")
        uploaded_file = st.file_uploader(
            "Choose an image file",
            type=["jpg", "jpeg", "png"],
            help="Upload a JPG or PNG image"
        )
        
        if uploaded_file is not None:
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
    
    with col2:
        st.subheader("Prediction Results")
        
        if uploaded_file is not None:
            # Make prediction
            with st.spinner("🔍 Analyzing image..."):
                result = detector.predict(image)
            
            if result:
                confidence = result['confidence']
                label = result['class']
                
                if label == 1:  # With mask
                    st.markdown("""
                    <div class="result-box-mask">
                        <h2>✅ MASK DETECTED</h2>
                        <p>The person in the image is wearing a face mask.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    prediction_color = "green"
                else:  # Without mask
                    st.markdown("""
                    <div class="result-box-nomask">
                        <h2>⚠️ NO MASK DETECTED</h2>
                        <p>The person in the image is NOT wearing a face mask.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    prediction_color = "red"
                
                # Display confidence
                st.divider()
                
                col_conf1, col_conf2, col_conf3 = st.columns(3)
                
                with col_conf1:
                    st.metric("Confidence Score", f"{confidence:.1%}", 
                             delta=f"{(confidence-50):.1%}" if confidence > 50 else f"{(confidence-50):.1%}")
                
                with col_conf2:
                    st.metric("Prediction", "MASK" if label == 1 else "NO MASK")
                
                with col_conf3:
                    st.metric("Status", "✅ Safe" if label == 1 else "⚠️ Alert")
                
                # Confidence visualization
                st.subheader("Prediction Confidence")
                fig = go.Figure(data=[
                    go.Bar(
                        x=['No Mask', 'With Mask'],
                        y=[result['probabilities']['No Mask'], result['probabilities']['Mask']],
                        marker=dict(color=['#ef4444', '#10b981'])
                    )
                ])
                fig.update_layout(
                    title="Model Confidence Distribution",
                    xaxis_title="Prediction Class",
                    yaxis_title="Confidence Score",
                    height=400,
                    showlegend=False
                )
                st.plotly_chart(fig, use_container_width=True)
        
        else:
            st.info("👈 Upload an image to get started!")

elif mode == "Batch Processing":
    st.title("📁 Batch Image Processing")
    
    st.markdown("""
    <div class="info-box">
        <h3>📂 Batch Processing Mode</h3>
        <p>Process multiple images at once and get a comprehensive report with statistics.</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        uploaded_files = st.file_uploader(
            "Upload multiple images",
            type=["jpg", "jpeg", "png"],
            accept_multiple_files=True,
            help="Upload multiple images to process in batch"
        )
    
    with col2:
        if uploaded_files:
            st.metric("Images Uploaded", len(uploaded_files))
    
    if uploaded_files:
        st.divider()
        
        with st.spinner(f"🔍 Processing {len(uploaded_files)} images..."):
            results_list = []
            
            for idx, uploaded_file in enumerate(uploaded_files):
                image = Image.open(uploaded_file)
                result = detector.predict(image)
                
                if result:
                    results_list.append({
                        'filename': uploaded_file.name,
                        'prediction': result['class'],
                        'confidence': result['confidence'],
                        'image': image
                    })
            
        # Display results
        if results_list:
            # Statistics
            col1, col2, col3, col4 = st.columns(4)
            
            with_mask = sum(1 for r in results_list if r['prediction'] == 1)
            without_mask = sum(1 for r in results_list if r['prediction'] == 0)
            avg_confidence = np.mean([r['confidence'] for r in results_list])
            
            with col1:
                st.metric("Total Images", len(results_list))
            
            with col2:
                st.metric("With Mask", with_mask)
            
            with col3:
                st.metric("Without Mask", without_mask)
            
            with col4:
                st.metric("Avg Confidence", f"{avg_confidence:.1%}")
            
            st.divider()
            
            # Results table
            st.subheader("📊 Detailed Results")
            
            table_data = []
            for r in results_list:
                table_data.append({
                    'Image': r['filename'],
                    'Prediction': '✅ MASK' if r['prediction'] == 1 else '⚠️ NO MASK',
                    'Confidence': f"{r['confidence']:.1%}"
                })
            
            st.dataframe(
                table_data,
                use_container_width=True,
                hide_index=True
            )
            
            # Chart
            st.subheader("📈 Statistics Chart")
            fig = go.Figure(data=[
                go.Pie(
                    labels=['With Mask', 'Without Mask'],
                    values=[with_mask, without_mask],
                    marker=dict(colors=['#10b981', '#ef4444']),
                    textposition='inside',
                    textinfo='label+percent'
                )
            ])
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
            
            # Gallery
            st.subheader("🖼️ Image Gallery")
            
            cols = st.columns(3)
            for idx, result in enumerate(results_list):
                with cols[idx % 3]:
                    st.image(result['image'], caption=f"{result['filename']}\n{'✅ MASK' if result['prediction'] == 1 else '⚠️ NO MASK'}", use_column_width=True)

else:  # About
    st.title("ℹ️ About This Project")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 📚 Project Overview
        
        This Face Mask Detection project uses deep learning to automatically detect whether a person is wearing a face mask in images.
        
        **Dataset:**
        - Total Images: 7,553
        - With Mask: 3,725 images
        - Without Mask: 3,828 images
        
        **Training:**
        - Train/Test Split: 80/20
        - Image Size: 128×128 pixels
        - Color Format: RGB
        """)
    
    with col2:
        st.markdown("""
        ### 🤖 Model Architecture
        
        - **Convolutional Layer 1**: 32 filters, 3×3 kernel
        - **Max Pooling**: 2×2 pool size
        - **Convolutional Layer 2**: 64 filters, 3×3 kernel
        - **Max Pooling**: 2×2 pool size
        - **Dense Layer**: 128 neurons with ReLU
        - **Dropout**: 0.5
        - **Dense Layer**: 64 neurons with ReLU
        - **Output**: 2 neurons (Sigmoid)
        
        **Performance:**
        - Expected Accuracy: 90-95%
        - Optimizer: Adam
        - Loss: Sparse Categorical Crossentropy
        """)
    
    st.divider()
    
    st.markdown("""
    ### 🎯 Use Cases
    
    - **Workplace Safety**: Monitor mask compliance in offices and factories
    - **Healthcare**: Enforce mask policies in hospitals and clinics
    - **Retail**: Ensure customer safety in stores
    - **Security**: Monitor public spaces for health compliance
    - **Research**: Study mask-wearing patterns and compliance
    """)
    
    st.divider()
    
    st.markdown("""
    ### 💻 Technologies Used
    
    - **Framework**: TensorFlow/Keras
    - **Frontend**: Streamlit
    - **Image Processing**: OpenCV, Pillow
    - **Visualization**: Plotly
    - **Language**: Python 3.7+
    """)
    
    st.divider()
    
    # Footer
    st.markdown("""
    <div style="text-align: center; margin-top: 50px; padding: 20px; background-color: #f0f2f6; border-radius: 10px;">
        <p>🎓 <strong>Face Mask Detection AI</strong> | Powered by Deep Learning</p>
        <p>Last Updated: 2026-07-01</p>
    </div>
    """, unsafe_allow_html=True)
