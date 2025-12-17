# Project 3: Handwritten Digit Recognition (MNIST)

## 📝 Project Overview
Recognize handwritten digits (0-9) using neural networks!

**What you'll learn:**
- Working with image data
- Building neural networks
- Deep learning basics
- Model optimization

## 📊 Dataset
- **MNIST Dataset**
- **28×28 pixel grayscale images**
- **10,000 test images**
- **60,000 training images**
- **Classes:** 0-9 (digits)

## 🎯 Tasks

### Task 1: Load and Explore Data
- Load MNIST dataset
- Display sample digits
- Understand image format
- Check data distribution

### Task 2: Data Preprocessing
- Flatten images or use as is
- Normalize pixel values (0-1)
- One-hot encode labels
- Split into train/test

### Task 3: Build Neural Network
Simple architecture:
```
Input Layer (784 nodes)
  ↓
Dense Layer (128 nodes, ReLU)
  ↓
Dense Layer (64 nodes, ReLU)
  ↓
Output Layer (10 nodes, Softmax)
```

### Task 4: Train Model
- Compile model
- Train with epochs
- Monitor loss and accuracy
- Avoid overfitting

### Task 5: Evaluate
- Test accuracy
- Confusion matrix
- Per-digit accuracy
- Visualize errors

### Task 6: Visualizations
- Plot training history
- Show predictions on test images
- Display common mistakes
- Confusion matrix heatmap

### Task 7: Advanced (Optional)
- Try CNN (Convolutional Network)
- Data augmentation
- Hyperparameter tuning
- Model compression

## 💻 Code Template

```python
import tensorflow as tf
from tensorflow import keras
from sklearn.metrics import confusion_matrix

# Load data
(X_train, y_train), (X_test, y_test) = keras.datasets.mnist.load_data()

# Preprocess
X_train = X_train.reshape(-1, 28*28) / 255
X_test = X_test.reshape(-1, 28*28) / 255
y_train = keras.utils.to_categorical(y_train)
y_test = keras.utils.to_categorical(y_test)

# Build model
model = keras.Sequential([
    keras.layers.Dense(128, activation='relu', input_shape=(784,)),
    keras.layers.Dense(64, activation='relu'),
    keras.layers.Dense(10, activation='softmax')
])

# Train
model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(X_train, y_train, epochs=10, batch_size=32, validation_split=0.2)

# Evaluate
loss, accuracy = model.evaluate(X_test, y_test)
print(f'Accuracy: {accuracy:.2%}')
```

## 🎨 Visualizations

- Sample digits grid
- Training/validation curves
- Prediction samples
- Confusion matrix
- Error analysis
- Filters visualization (for CNN)

## 📈 Success Criteria

- Accuracy > 95%
- Fast inference time
- Good generalization
- Few false positives

## 🚀 Extensions

- **CNN Architecture:**
  - Convolutional layers
  - Max pooling
  - Dropout for regularization

- **Advanced:**
  - Batch normalization
  - Learning rate scheduling
  - Model ensemble

- **Deployment:**
  - Save model
  - Create inference API
  - Web interface

## 📚 Related Topics

- Convolutional Neural Networks
- Image preprocessing
- Deep learning best practices
- Model optimization

---

Ready to recognize digits? Let's go!
