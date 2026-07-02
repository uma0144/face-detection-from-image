import streamlit as st
import os

def create_sidebar():
    """Create sidebar with navigation and info"""
    with st.sidebar:
        st.title("⚙️ Settings")
        mode = st.radio("Select Mode", ["Single Image", "Batch Processing", "About"])
        
        st.divider()
        st.markdown("""
        ### 📊 Model Info
        - **Architecture**: CNN with 2 Conv layers
        - **Input Size**: 128×128 pixels
        - **Classes**: 2 (With Mask / Without Mask)
        - **Framework**: TensorFlow/Keras
        """)
        
        st.divider()
        st.markdown("""
        ### 💡 Tips
        1. Upload a clear face image for best results
        2. Ensure good lighting in the image
        3. Face should be clearly visible
        4. Supported formats: JPG, PNG
        """)
    
    return mode


def apply_custom_css():
    """Apply custom CSS styling"""
    st.markdown("""
        <style>
        .main {
            padding: 0rem 1rem;
        }
        .stMetric {
            background-color: #f0f2f6;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #1f77b4;
        }
        .header-title {
            text-align: center;
            color: #1f77b4;
            margin-bottom: 30px;
            font-size: 3em;
            font-weight: bold;
        }
        .info-box {
            background-color: #e8f4f8;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #0891b2;
            margin-bottom: 20px;
        }
        .result-box-mask {
            background-color: #d1fae5;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #10b981;
            margin: 20px 0;
        }
        .result-box-nomask {
            background-color: #fee2e2;
            padding: 20px;
            border-radius: 10px;
            border-left: 5px solid #ef4444;
            margin: 20px 0;
        }
        </style>
    """, unsafe_allow_html=True)


def setup_page_config():
    """Configure Streamlit page settings"""
    st.set_page_config(
        page_title="Face Mask Detection AI",
        page_icon="😷",
        layout="wide",
        initial_sidebar_state="expanded"
    )
