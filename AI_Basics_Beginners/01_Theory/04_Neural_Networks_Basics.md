# 4. Neural Networks - The Brain-Inspired Algorithm

## 🧠 What is a Neural Network?

A **neural network** is an algorithm inspired by how the brain works.

Just like the brain has neurons connected together, artificial neural networks have computational units (neurons) connected together.

**Brain Analogy:**
```
Biological Brain          Artificial Neural Network
   Neurons       ────>        Nodes/Units
   Synapses      ────>        Weights
   Learning      ────>        Adjusting weights
```

## 🏗️ Structure of a Neural Network

### Basic Components

#### 1. **Neurons (Nodes)**
Simple computational units that:
- Receive inputs
- Apply weights to each input
- Sum weighted inputs
- Apply activation function
- Pass to next layer

**Formula:**
```
output = activation_function(w1×x1 + w2×x2 + ... + b)

Where:
x1, x2 = inputs
w1, w2 = weights (learnable)
b = bias (learnable)
```

#### 2. **Weights**
- Determine how important each input is
- Started as random values
- Adjusted during training
- Learning = Finding right weights

#### 3. **Bias**
- Adds flexibility to model
- Like "intercept" in linear regression
- Also learned during training

#### 4. **Activation Functions**
Applied after summing weighted inputs

**Common Activation Functions:**

**ReLU (Rectified Linear Unit)**
```
If input > 0: output = input
If input ≤ 0: output = 0

Simple and popular for hidden layers
```

**Sigmoid**
```
Squeezes output between 0 and 1
Used for binary classification
```

**Tanh**
```
Squeezes output between -1 and 1
Similar to sigmoid
```

**Softmax**
```
Converts outputs to probabilities
Used for multi-class classification
```

## 🧬 Network Layers

### 1. **Input Layer**
- Receives raw data
- One node per feature
- No computation

### 2. **Hidden Layers**
- Process information
- Can have many layers (deep learning)
- Each layer learns more complex patterns

### 3. **Output Layer**
- Produces final prediction
- For regression: 1 node
- For classification: 1 node per class

**Visual Structure:**
```
Input Layer    Hidden Layer 1   Hidden Layer 2   Output Layer
(Features)     (4 neurons)      (3 neurons)      (2 classes)

    x1    ──┐
    x2    ──┼─ ◯ ──┐
    x3    ──┼─ ◯ ──┼─ ◯ ──┐
    x4    ──┼─ ◯ ──┼─ ◯ ──┤
           ─┼─ ◯ ──┴─ ◯ ──┴─ ◯ → Class A
           ─┴──────────────────── ◯ → Class B
```

## 🎓 How Neural Networks Learn

### Forward Pass
Data goes through network:
```
Input → Layer 1 → Layer 2 → Layer 3 → Output
```

### Calculate Loss
Compare prediction with actual answer:
```
Loss = (predicted - actual)²
```

### Backward Pass (Backpropagation)
Calculate how much each weight contributed to error

### Update Weights
Adjust weights to reduce error

**Analogy:** Tuning an old radio until you find the right station

## 📚 Types of Neural Networks

### 1. **Feedforward Neural Networks (MLP)**
Simplest type, good for beginners

**Use for:** Classification, regression, tabular data

**Code Example:**
```python
from tensorflow import keras

model = keras.Sequential([
    keras.layers.Dense(64, activation='relu', input_shape=(input_dim,)),
    keras.layers.Dense(32, activation='relu'),
    keras.layers.Dense(1, activation='sigmoid')  # Binary classification
])

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
```

### 2. **Convolutional Neural Networks (CNN)**
For image processing

**Why special for images:**
- Detect edges, shapes, textures
- Each layer learns more complex features

**Use for:** Image classification, object detection

### 3. **Recurrent Neural Networks (RNN)**
For sequential data (time series, text)

**Why special for sequences:**
- Memory of previous inputs
- Good for dependencies over time

**Use for:** Text generation, speech recognition, stock prediction

### 4. **Transformers**
Latest architecture, very powerful

**Used in:** GPT, BERT, modern AI

## 🎯 Training Process

### 1. **Forward Pass**
```
Input → Network → Prediction
```

### 2. **Calculate Loss**
How wrong was the prediction?

### 3. **Backward Pass**
Calculate error gradient for each weight

### 4. **Update Weights**
Use gradient descent to move weights in right direction

### 5. **Repeat**
Until loss is minimized

## ⚙️ Key Training Concepts

### Learning Rate
Controls how much weights change per step
```
Too high: Misses optimal point
Too low: Training takes forever
```

### Epochs
Number of times to go through entire dataset
```
More epochs = more training (but watch for overfitting)
```

### Batch Size
Number of samples before updating weights
```
Smaller batch = more updates, noisier
Larger batch = fewer updates, smoother
```

### Optimizer
Algorithm for updating weights (Adam, SGD, RMSprop)

## ⚠️ Challenges & Solutions

### Overfitting
Model memorizes training data

**Solutions:**
- Use test set
- Add dropout (randomly disable neurons)
- L1/L2 regularization
- More training data

### Vanishing Gradient
Gradients become too small in deep networks

**Solutions:**
- Use ReLU activation
- Batch normalization
- Good weight initialization

### Slow Training
Takes too long to train

**Solutions:**
- Use GPU
- Reduce network size
- Better learning rate

## 📊 Evaluating Neural Networks

### For Classification
- Accuracy
- Precision, Recall
- F1 Score
- Confusion Matrix

### For Regression
- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- R² Score

## 💡 When to Use Neural Networks

### Good For:
✅ Large complex datasets
✅ Image/audio/video data
✅ Sequential data
✅ When simpler models fail

### Not Ideal For:
❌ Very small datasets (needs lots of data)
❌ Need interpretability (black box)
❌ Limited computational resources
❌ Simple linear problems

## 🚀 Neural Network Workflow

```
1. Prepare Data
   ├─ Clean
   ├─ Normalize
   └─ Split (train/test)
   
2. Build Model
   ├─ Choose architecture
   ├─ Add layers
   └─ Configure
   
3. Train
   ├─ Forward pass
   ├─ Calculate loss
   ├─ Backward pass
   └─ Repeat until convergence
   
4. Evaluate
   ├─ Check test accuracy
   ├─ Look for overfitting
   └─ Visualize results
   
5. Deploy
   └─ Use for predictions
```

## 📝 Simple Example - Binary Classification

```python
import tensorflow as tf
from tensorflow import keras

# 1. Create model
model = keras.Sequential([
    keras.layers.Dense(64, activation='relu', input_shape=(20,)),
    keras.layers.Dense(32, activation='relu'),
    keras.layers.Dense(1, activation='sigmoid')
])

# 2. Compile
model.compile(
    optimizer='adam',
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# 3. Train
model.fit(X_train, y_train, epochs=10, batch_size=32)

# 4. Evaluate
loss, accuracy = model.evaluate(X_test, y_test)

# 5. Predict
predictions = model.predict(new_data)
```

## 💡 Key Takeaways

✅ Neural networks are inspired by brains
✅ Consist of layers of interconnected neurons
✅ Learn by adjusting weights
✅ Use forward and backward passes
✅ Good for complex patterns
✅ Require lots of data
✅ Can be slow to train

---

Next: Build your first neural network!
