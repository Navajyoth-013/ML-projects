"""
DATA LOADING AND EXPLORATION
Goal: Learn how to load data and understand it before building models

In this script, you'll learn:
- How to load data from files
- Basic exploration with Pandas
- Understanding data statistics
- Visualizing data
- Handling missing values
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler

# Make plots look nice
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

print("=" * 60)
print("STEP 1: IMPORT LIBRARIES")
print("=" * 60)
print('✅ Libraries imported successfully!\n')

# =============================================================================
print("STEP 2: LOAD SAMPLE DATA (Iris Dataset)")
print("=" * 60)
print("The Iris dataset is perfect for beginners!")
print("- 150 flowers")
print("- 4 measurements (features): sepal length, sepal width, petal length, petal width")
print("- 3 species (target): Setosa, Versicolor, Virginica\n")

# Load the dataset
iris = load_iris()

# Create a DataFrame
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['Species'] = iris.target_names[iris.target]

print('✅ Data loaded successfully!')
print(f'Shape: {df.shape}')
print(f'Rows: {df.shape[0]}, Columns: {df.shape[1]}\n')

# =============================================================================
print("STEP 3: FIRST LOOK AT THE DATA")
print("=" * 60)

# See first 5 rows
print('First 5 rows:')
print(df.head())

print('\nLast 5 rows:')
print(df.tail())

# =============================================================================
print("\n" + "=" * 60)
print("STEP 4: GET INFORMATION ABOUT THE DATASET")
print("=" * 60)

print('\nDataset Info:')
df.info()

print('\nData Types:')
print(df.dtypes)

# =============================================================================
print("\n" + "=" * 60)
print("STEP 5: STATISTICAL SUMMARY")
print("=" * 60)

print('\nStatistical Summary:')
print(df.describe())

print('\nSpecies Distribution:')
print(df['Species'].value_counts())

print('\nPercentage:')
print(df['Species'].value_counts(normalize=True) * 100)

# =============================================================================
print("\n" + "=" * 60)
print("STEP 6: CHECK FOR MISSING VALUES")
print("=" * 60)

print('Missing Values:')
print(df.isnull().sum())

print('\nTotal missing values:', df.isnull().sum().sum())
print('✅ No missing values in this dataset!')

# =============================================================================
print("\n" + "=" * 60)
print("STEP 7: VISUALIZE THE DATA")
print("=" * 60)

# Distribution of sepal length
print("\nCreating visualizations...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Histogram
sns.histplot(data=df, x='sepal length (cm)', hue='Species', bins=15, ax=axes[0])
axes[0].set_title('Distribution of Sepal Length by Species')

# Box plot
sns.boxplot(data=df, x='Species', y='sepal length (cm)', ax=axes[1])
axes[1].set_title('Sepal Length Box Plot')

plt.tight_layout()
plt.savefig('01_sepal_length_distribution.png', dpi=100, bbox_inches='tight')
print("✅ Saved: 01_sepal_length_distribution.png")
plt.close()

# Scatter plot: Sepal vs Petal
plt.figure(figsize=(10, 7))
sns.scatterplot(data=df, x='sepal length (cm)', y='petal length (cm)', hue='Species', s=100)
plt.title('Sepal Length vs Petal Length')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.tight_layout()
plt.savefig('02_sepal_vs_petal.png', dpi=100, bbox_inches='tight')
print("✅ Saved: 02_sepal_vs_petal.png")
plt.close()

# Correlation heatmap
plt.figure(figsize=(8, 6))
correlation = df.drop('Species', axis=1).corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0, fmt='.2f')
plt.title('Feature Correlation Matrix')
plt.tight_layout()
plt.savefig('03_correlation_heatmap.png', dpi=100, bbox_inches='tight')
print("✅ Saved: 03_correlation_heatmap.png")
plt.close()

# =============================================================================
print("\n" + "=" * 60)
print("STEP 8: DATA PREPROCESSING")
print("=" * 60)
print("Preparing data for machine learning models\n")

# Separate features (X) and target (y)
X = df.drop('Species', axis=1)  # Features
y = df['Species']  # Target

print('Features (X):')
print(X.head())
print(f'Shape: {X.shape}')

print('\nTarget (y):')
print(y.head())
print(f'Shape: {y.shape}')

# Normalize features (scale to 0-1)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

print('\n' + "=" * 60)
print("SCALING FEATURES")
print("=" * 60)
print('Original features (first 5 rows):')
print(X.head())

print('\nScaled features (first 5 rows):')
print(X_scaled[:5])

print('\n✅ Features normalized!')

# =============================================================================
print("\n" + "=" * 60)
print("KEY TAKEAWAYS")
print("=" * 60)
print("""
✅ Load data with pd.read_csv() or from sklearn datasets
✅ Use .head(), .info(), .describe() to explore data
✅ Check for missing values with .isnull()
✅ Visualize data to find patterns
✅ Separate features (X) and target (y)
✅ Scale features for better model performance

NEXT: Build your first machine learning model!
""")
