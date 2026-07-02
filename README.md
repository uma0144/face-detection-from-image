# Face Mask Detection using CNN

A deep learning project that uses Convolutional Neural Networks (CNN) to detect whether a person is wearing a face mask or not in an image.

## Project Overview

This project implements a CNN model trained on a face mask detection dataset to classify images into two categories:
- **With Mask** (1)
- **Without Mask** (0)

The model achieves reliable accuracy in detecting face masks and can be used for real-time surveillance, security systems, and compliance monitoring.

## Dataset

- **Source**: Kaggle Face Mask Dataset (omkargurav/face-mask-dataset)
- **Total Images**: 7,553
  - With Mask: 3,725 images
  - Without Mask: 3,828 images
- **Image Size**: Resized to 128×128 pixels
- **Format**: RGB color images

The dataset is split into 80% training and 20% testing data.

## Model Architecture

The CNN model consists of:

1. **Convolutional Layer 1**: 32 filters, 3×3 kernel, ReLU activation
2. **Max Pooling 1**: 2×2 pool size
3. **Convolutional Layer 2**: 64 filters, 3×3 kernel, ReLU activation
4. **Max Pooling 2**: 2×2 pool size
5. **Flatten Layer**: Converts feature maps to 1D vector
6. **Dense Layer 1**: 128 neurons, ReLU activation, Dropout (0.5)
7. **Dense Layer 2**: 64 neurons, ReLU activation, Dropout (0.5)
8. **Output Layer**: 2 neurons, Sigmoid activation (Binary Classification)

**Optimizer**: Adam  
**Loss Function**: Sparse Categorical Crossentropy  
**Metrics**: Accuracy

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup

1. Clone or download the project:
```bash
cd face-mask-detection
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Dependencies

- numpy==1.24.3
- opencv-python==4.8.1.78
- matplotlib==3.7.2
- Pillow==10.0.0
- scikit-learn==1.3.1
- tensorflow==2.13.0
- keras==2.13.0

## Usage

### Running the Jupyter Notebook

Open and run the notebook to train and test the model:
```bash
jupyter notebook "model/DL Project 5. face Mask Detection using CNN.ipynb"
```

### Using the Python Script

```python
# Import libraries
import cv2
import numpy as np
from tensorflow import keras

# Load the trained model
model = keras.models.load_model('path_to_model')

# Load and preprocess image
image = cv2.imread('path_to_image.jpg')
image_resized = cv2.resize(image, (128, 128))
image_scaled = image_resized / 255
image_reshaped = np.reshape(image_scaled, [1, 128, 128, 3])

# Make prediction
prediction = model.predict(image_reshaped)
label = np.argmax(prediction)

# Output result
if label == 1:
    print('Person is wearing a mask')
else:
    print('Person is not wearing a mask')
```

## Project Structure

```
face-mask-detection/
├── data/
│   ├── with_mask/          # Images with masks
│   └── without_mask/       # Images without masks
├── model/
│   └── DL Project 5. face Mask Detection using CNN.ipynb
├── main.py                 # Main Python script
├── requirements.txt        # Project dependencies
├── README.md              # Project documentation
└── pyproject.toml         # Project configuration
```

## Results

- **Training Epochs**: 5
- **Training Accuracy**: ~95%+
- **Validation Accuracy**: ~92%+
- **Test Accuracy**: Varies based on dataset quality

The model shows good generalization with minimal overfitting thanks to dropout layers and train-test split.

## Features

✅ Binary classification (with/without mask)  
✅ Image preprocessing and normalization  
✅ Data augmentation support  
✅ Dropout layers to prevent overfitting  
✅ Performance visualization with accuracy and loss plots  
✅ Easy-to-use prediction system  

## Future Improvements

- Implement real-time video detection using webcam
- Add multi-face detection capability
- Deploy as a REST API or web application
- Optimize model for mobile devices
- Test with different environmental conditions

## License

This project is open source and available for educational and research purposes.

## Author

Face Mask Detection Project

## References

- [Kaggle Face Mask Dataset](https://www.kaggle.com/datasets/omkargurav/face-mask-dataset)
- [TensorFlow/Keras Documentation](https://www.tensorflow.org/guide)
- [CNN Basics](https://en.wikipedia.org/wiki/Convolutional_neural_network)
