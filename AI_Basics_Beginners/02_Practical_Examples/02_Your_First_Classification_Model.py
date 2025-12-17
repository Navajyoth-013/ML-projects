"""
YOUR FIRST CLASSIFICATION MODEL
Goal: Build your first working machine learning model!

In this script, you'll learn:
- Split data into training and testing sets
- Build a simple classification model
- Train the model
- Make predictions
- Evaluate performance
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

print("=" * 70)
print("STEP 1: IMPORT LIBRARIES AND LOAD DATA")
print("=" * 70)

# Load data
iris = load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['Species'] = iris.target_names[iris.target]

print('✅ Libraries and data loaded!')
print(f'Dataset shape: {df.shape}\n')

# =============================================================================
print("STEP 2: PREPARE FEATURES AND TARGET")
print("=" * 70)

# Separate features and target
X = df.drop('Species', axis=1)
y = df['Species']

print('Features shape:', X.shape)
print('Target shape:', y.shape)
print('\nTarget classes:', y.unique())
print()

# =============================================================================
print("STEP 3: SPLIT DATA INTO TRAINING AND TESTING SETS")
print("=" * 70)
print("""
WHY SPLIT?
- Training set: Teach the model
- Testing set: Check if it works on new data

80-20 RULE: 80% for training, 20% for testing
""")

# Split data (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2,      # 20% for testing
    random_state=42,    # For reproducibility
    stratify=y          # Keep class distribution
)

print('Training set size:', X_train.shape[0])
print('Testing set size:', X_test.shape[0])

print('\nTraining set class distribution:')
print(y_train.value_counts())

print('\nTesting set class distribution:')
print(y_test.value_counts())
print()

# =============================================================================
print("STEP 4: CREATE AND TRAIN THE MODEL")
print("=" * 70)
print("Using Decision Tree Classifier - perfect for beginners!\n")

# Create the model
model = DecisionTreeClassifier(
    max_depth=3,          # Limit depth to avoid overfitting
    random_state=42
)

# Train the model
model.fit(X_train, y_train)

print('✅ Model trained successfully!')
print('\nModel parameters:')
print('- Algorithm: Decision Tree')
print('- Max Depth: 3')
print(f'- Number of features: {X_train.shape[1]}')
print()

# =============================================================================
print("STEP 5: MAKE PREDICTIONS")
print("=" * 70)

# Make predictions on training set
y_train_pred = model.predict(X_train)

# Make predictions on testing set
y_test_pred = model.predict(X_test)

print('First 10 predictions:')
print('Actual:    ', y_test.values[:10])
print('Predicted: ', y_test_pred[:10])

matches = (y_test.values[:10] == y_test_pred[:10]).sum()
print(f'\nMatches: {matches} / 10')
print()

# =============================================================================
print("STEP 6: EVALUATE MODEL PERFORMANCE")
print("=" * 70)

# Calculate accuracy
train_accuracy = accuracy_score(y_train, y_train_pred)
test_accuracy = accuracy_score(y_test, y_test_pred)

print('📊 Model Performance:')
print(f'Training Accuracy: {train_accuracy:.2%}')
print(f'Testing Accuracy:  {test_accuracy:.2%}')

if train_accuracy - test_accuracy > 0.1:
    print('⚠️ Warning: Model might be overfitting!')
else:
    print('✅ Model generalizes well!')
print()

# Detailed classification report
print('\nDetailed Classification Report:')
print(classification_report(y_test, y_test_pred))

# Confusion Matrix
cm = confusion_matrix(y_test, y_test_pred)
print('\nConfusion Matrix:')
print(cm)

# Visualize confusion matrix
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=iris.target_names,
            yticklabels=iris.target_names)
plt.title('Confusion Matrix')
plt.ylabel('Actual')
plt.xlabel('Predicted')
plt.tight_layout()
plt.savefig('04_confusion_matrix.png', dpi=100, bbox_inches='tight')
print('\n✅ Saved: 04_confusion_matrix.png')
plt.close()

# =============================================================================
print("\nSTEP 7: FEATURE IMPORTANCE")
print("=" * 70)

# Get feature importance
feature_importance = pd.DataFrame({
    'Feature': X.columns,
    'Importance': model.feature_importances_
}).sort_values('Importance', ascending=False)

print('Feature Importance:')
print(feature_importance)

# Visualize
plt.figure(figsize=(10, 6))
sns.barplot(data=feature_importance, x='Importance', y='Feature')
plt.title('Feature Importance in Decision Tree')
plt.xlabel('Importance Score')
plt.tight_layout()
plt.savefig('05_feature_importance.png', dpi=100, bbox_inches='tight')
print('\n✅ Saved: 05_feature_importance.png')
plt.close()

# =============================================================================
print("\nSTEP 8: MAKE PREDICTION ON NEW DATA")
print("=" * 70)

# Create a new flower (example data)
new_flower = pd.DataFrame({
    'sepal length (cm)': [5.5],
    'sepal width (cm)': [3.0],
    'petal length (cm)': [4.5],
    'petal width (cm)': [1.5]
})

print('New flower measurements:')
print(new_flower)

# Make prediction
prediction = model.predict(new_flower)[0]
probability = model.predict_proba(new_flower)[0]

print(f'\n🌸 Predicted Species: {prediction}')
print('\nProbabilities:')
for species, prob in zip(iris.target_names, probability):
    print(f'  {species}: {prob:.2%}')

# =============================================================================
print("\n" + "=" * 70)
print("SUMMARY: YOUR FIRST MODEL! 🎉")
print("=" * 70)
print("""
WHAT YOU LEARNED:
✅ Split data into training and testing sets
✅ Create a Decision Tree classifier
✅ Train a model on data
✅ Make predictions on new data
✅ Evaluate performance with accuracy
✅ Understand confusion matrix
✅ Identify important features

TRY THIS:
- Change max_depth and see how accuracy changes
- Try different classifiers (RandomForest, LogisticRegression)
- Create your own new flower and predict its species!
""")

print("=" * 70)
print("Script completed successfully!")
print("=" * 70)
