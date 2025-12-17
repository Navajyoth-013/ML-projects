# Quick Reference Guides

## 🚀 Getting Started Checklist

- [ ] Install Python 3.8+
- [ ] Install Jupyter Notebook
- [ ] Install required libraries: `pip install -r requirements.txt`
- [ ] Read the main README
- [ ] Start with Theory: `01_What_is_AI_and_ML.md`
- [ ] Run first practical example
- [ ] Pick a project and build!

## 📚 Recommended Learning Path

### Week 1-2: Foundations
1. Read: `01_What_is_AI_and_ML.md`
2. Read: `02_Supervised_Learning.md`
3. Practice: `01_Data_Loading_and_Exploration.ipynb`
4. Practice: `02_Your_First_Classification_Model.ipynb`

### Week 3: Algorithms Deep Dive
1. Read: `03_Unsupervised_Learning.md`
2. Read: `04_Neural_Networks_Basics.md`
3. Practice: `03_Regression_Example.ipynb`

### Week 4-5: Projects
1. Start Project 1: Iris Classification
2. Start Project 2: House Price Prediction
3. Choose one project to complete fully

### Week 6+: Advanced
1. Try Project 3: Neural Networks
2. Try Project 4: Clustering
3. Build your own project

## 🎯 Algorithm Cheat Sheet

### Classification (Predicting Categories)

| Algorithm | Best For | Pros | Cons |
|-----------|----------|------|------|
| **Logistic Regression** | Linear problems | Simple, fast | Limited to linear |
| **Decision Tree** | Non-linear | Interpretable | Overfits easily |
| **Random Forest** | Complex patterns | Very accurate | Slow |
| **SVM** | High dimensions | Powerful | Hard to tune |
| **KNN** | Local patterns | Simple | Slow for big data |
| **Naive Bayes** | Text, spam | Fast | Assumes independence |

### Regression (Predicting Numbers)

| Algorithm | Best For | Pros | Cons |
|-----------|----------|------|------|
| **Linear Regression** | Linear trends | Simple, fast | Only linear |
| **Polynomial Regression** | Curved trends | More flexible | Overfits |
| **Decision Tree** | Non-linear | Interpretable | Overfits |
| **Random Forest** | Complex patterns | Accurate | Black box |
| **SVR** | Non-linear | Powerful | Hard to tune |

### Unsupervised (Finding Patterns)

| Algorithm | Best For | Pros | Cons |
|-----------|----------|------|------|
| **K-Means** | Clusters | Fast, simple | Need to specify K |
| **Hierarchical** | Hierarchy | Shows tree | Slow |
| **DBSCAN** | Any shape | Finds outliers | Sensitive to params |
| **PCA** | Dimensionality | Visualization | Loses interpretability |

## 💻 Common Code Patterns

### Load Data
```python
import pandas as pd
df = pd.read_csv('data.csv')
```

### Train-Test Split
```python
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)
```

### Train Model
```python
from sklearn.algorithm_name import ModelName
model = ModelName()
model.fit(X_train, y_train)
```

### Make Predictions
```python
y_pred = model.predict(X_test)
```

### Evaluate
```python
from sklearn.metrics import accuracy_score, confusion_matrix
accuracy = accuracy_score(y_test, y_pred)
```

## 🔧 Common Issues & Solutions

### Problem: Data has missing values
**Solution:**
```python
df = df.dropna()  # Remove rows with missing values
# OR
df = df.fillna(df.mean())  # Fill with mean
```

### Problem: Features have different scales
**Solution:**
```python
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

### Problem: Model accuracy is low
**Solutions:**
- Get more data
- Try different algorithm
- Engineer better features
- Tune hyperparameters
- Check for data quality

### Problem: Model overfits (trains well, tests poorly)
**Solutions:**
- Use simpler model
- Add regularization
- Get more training data
- Use cross-validation
- Add dropout (neural networks)

### Problem: Model underfits (trains and tests poorly)
**Solutions:**
- Use more complex model
- Add more features
- Train longer
- Reduce regularization

## 📊 Evaluation Metrics Quick Reference

### Classification
- **Accuracy:** Percentage correct (good for balanced data)
- **Precision:** True positives / All positives (when false positives costly)
- **Recall:** True positives / Actual positives (when false negatives costly)
- **F1 Score:** Harmonic mean of precision and recall

### Regression
- **MAE:** Average absolute error
- **RMSE:** Root mean squared error (penalizes large errors)
- **R² Score:** % of variance explained (0-1, higher is better)

### Clustering
- **Silhouette Score:** How well separated are clusters (-1 to 1, higher is better)
- **Inertia:** How tight are clusters (lower is better)

## 🎓 Key Concepts Summary

| Concept | Meaning |
|---------|---------|
| **Features** | Input variables (X) |
| **Target** | Output/label (y) |
| **Training Set** | Data to teach the model |
| **Test Set** | Data to evaluate the model |
| **Overfitting** | Memorizes training data, fails on new data |
| **Underfitting** | Too simple, fails on training data |
| **Hyperparameter** | Settings you choose (not learned) |
| **Epoch** | One pass through training data |
| **Batch** | Group of samples before updating |
| **Learning Rate** | How much to adjust weights |
| **Gradient** | Direction of steepest increase |
| **Regularization** | Penalizing complex models |

## 🌐 Online Resources

- **Scikit-learn Documentation:** https://scikit-learn.org
- **TensorFlow/Keras:** https://tensorflow.org
- **Pandas Documentation:** https://pandas.pydata.org
- **Matplotlib Tutorial:** https://matplotlib.org
- **Kaggle Datasets:** https://kaggle.com/datasets
- **ML Mastery:** https://machinelearningmastery.com

## 🎯 Tips for Success

1. **Start Simple:** Use simple models first, then increase complexity
2. **Understand Your Data:** EDA is crucial
3. **Don't Obsess Over Accuracy:** Other metrics matter too
4. **Avoid Overfitting:** Use test set properly
5. **Document Everything:** Keep notes of what you try
6. **Visualize Results:** Plots tell the story
7. **Ask Questions:** When stuck, go back to theory
8. **Practice:** Build many small projects
9. **Read Others' Code:** Learn from examples
10. **Have Fun:** ML is awesome!

---

Happy Learning! 🚀
