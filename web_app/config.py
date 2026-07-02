# Configuration settings for Face Mask Detection Web App

# Model settings
MODEL_PATH = "model/trained_model.h5"
MODEL_INPUT_SIZE = (128, 128)
MODEL_CLASSES = {0: "No Mask", 1: "Mask"}

# UI settings
PAGE_TITLE = "Face Mask Detection AI"
PAGE_ICON = "😷"
LAYOUT = "wide"

# Upload settings
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif'}
MAX_UPLOAD_SIZE = 50 * 1024 * 1024  # 50MB

# Batch processing settings
BATCH_SIZE_LIMIT = 50
BATCH_PROCESSING_WARNING = 20

# Confidence thresholds
CONFIDENCE_THRESHOLD_HIGH = 0.85
CONFIDENCE_THRESHOLD_MEDIUM = 0.60
CONFIDENCE_THRESHOLD_LOW = 0.00

# Colors for UI
COLOR_WITH_MASK = "#10b981"  # Green
COLOR_NO_MASK = "#ef4444"    # Red
COLOR_INFO = "#0891b2"       # Cyan
COLOR_WARNING = "#f97316"    # Orange

# Messages
MSG_UPLOAD_SUCCESS = "✅ Image uploaded successfully!"
MSG_UPLOAD_ERROR = "❌ Error uploading image"
MSG_PREDICTION_MASK = "✅ MASK DETECTED"
MSG_PREDICTION_NO_MASK = "⚠️ NO MASK DETECTED"
MSG_PROCESSING = "🔍 Analyzing image..."
MSG_BATCH_PROCESSING = "🔍 Processing images..."

# Statistics
STATS_FIELDS = ['filename', 'prediction', 'confidence']
