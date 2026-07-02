import cv2
import numpy as np
from PIL import Image
import tensorflow as tf
from tensorflow import keras


class MaskDetector:
    """
    Mask Detection Model Wrapper
    """
    
    def __init__(self, model_path=None):
        """Initialize the detector"""
        self.model = self.load_model(model_path)
        self.input_size = (128, 128)
        self.classes = {0: "No Mask", 1: "Mask"}
    
    def load_model(self, model_path):
        """Load the trained model"""
        try:
            if model_path and os.path.exists(model_path):
                return keras.models.load_model(model_path)
            else:
                # Return a dummy model for testing
                return self.create_dummy_model()
        except Exception as e:
            print(f"Error loading model: {e}")
            return self.create_dummy_model()
    
    def create_dummy_model(self):
        """Create a dummy model for testing"""
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import Conv2D, MaxPooling2D, Dense, Flatten, Dropout
        
        model = Sequential()
        model.add(Conv2D(32, kernel_size=(3,3), activation='relu', input_shape=(128,128,3)))
        model.add(MaxPooling2D(pool_size=(2,2)))
        model.add(Conv2D(64, kernel_size=(3,3), activation='relu'))
        model.add(MaxPooling2D(pool_size=(2,2)))
        model.add(Flatten())
        model.add(Dense(128, activation='relu'))
        model.add(Dropout(0.5))
        model.add(Dense(64, activation='relu'))
        model.add(Dropout(0.5))
        model.add(Dense(2, activation='softmax'))
        return model
    
    def preprocess_image(self, image):
        """Preprocess image for model"""
        try:
            # Convert to numpy array if PIL Image
            if isinstance(image, Image.Image):
                image_np = np.array(image)
            else:
                image_np = image
            
            # Resize
            image_resized = cv2.resize(image_np, self.input_size)
            
            # Normalize
            image_normalized = image_resized / 255.0
            
            return image_normalized
        except Exception as e:
            print(f"Error preprocessing image: {e}")
            return None
    
    def predict(self, image):
        """Make prediction on image"""
        try:
            # Preprocess
            preprocessed = self.preprocess_image(image)
            if preprocessed is None:
                return None
            
            # Reshape for model
            input_data = np.reshape(preprocessed, [1, 128, 128, 3])
            
            # Predict
            prediction = self.model.predict(input_data, verbose=0)
            
            confidence = float(np.max(prediction))
            class_idx = np.argmax(prediction[0])
            
            return {
                'class': class_idx,
                'class_name': self.classes[class_idx],
                'confidence': confidence,
                'probabilities': {
                    'No Mask': float(prediction[0][0]),
                    'Mask': float(prediction[0][1])
                }
            }
        except Exception as e:
            print(f"Error in prediction: {e}")
            return None
    
    def batch_predict(self, images):
        """Predict on multiple images"""
        results = []
        for image in images:
            result = self.predict(image)
            if result:
                results.append(result)
        return results


import os
