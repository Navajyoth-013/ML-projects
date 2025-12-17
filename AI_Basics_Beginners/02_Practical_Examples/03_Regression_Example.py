"""
YOUR FIRST REGRESSION MODEL
Goal: Predict numbers instead of categories

In this script, you'll learn:
- What is regression
- Build a Linear Regression model
- Handle real datasets
- Evaluate regression models
- Visualize predictions
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error

print("=" * 70)
print("STEP 1: IMPORT LIBRARIES AND CREATE SAMPLE DATA")
print("=" * 70)

# Create sample data
np.random.seed(42)

# House size in square meters
size = np.random.uniform(50, 300, 100)

# Price = 5000 * size + 50000 + noise
price = 5000 * size + 50000 + np.random.normal(0, 50000, 100)

# Create DataFrame
data = pd.DataFrame({
    'Size (sqm)': size,
    'Price ($)': price
})

print('✅ Libraries imported!')
print('Dataset created!')
print(data.head(10))
print(f'\nDataset shape: {data.shape}')
print()

# =============================================================================
print("STEP 2: EXPLORE THE DATA")
print("=" * 70)

print('Statistical Summary:')
print(data.describe())

print('\nCorrelation:')
print(data.corr())

# Visualize relationship
plt.figure(figsize=(10, 6))
plt.scatter(data['Size (sqm)'], data['Price ($)'], alpha=0.6, s=100)
plt.xlabel('House Size (sqm)', fontsize=12)
plt.ylabel('Price ($)', fontsize=12)
plt.title('House Size vs Price', fontsize=14)
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('06_house_size_vs_price.png', dpi=100, bbox_inches='tight')
print('\n✅ Saved: 06_house_size_vs_price.png')
plt.close()

print('💡 Clear positive relationship: Larger houses cost more!')
print()

# =============================================================================
print("STEP 3: PREPARE DATA FOR MODEL")
print("=" * 70)

# Separate features and target
X = data[['Size (sqm)']].values  # Features
y = data['Price ($)'].values      # Target

print('Features shape:', X.shape)
print('Target shape:', y.shape)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2,
    random_state=42
)

print(f'\nTraining set: {X_train.shape[0]} samples')
print(f'Testing set: {X_test.shape[0]} samples')
print()

# =============================================================================
print("STEP 4: TRAIN THE MODEL")
print("=" * 70)

# Create and train model
model = LinearRegression()
model.fit(X_train, y_train)

print('✅ Model trained!')
print(f'\nModel equation: Price = {model.coef_[0]:.2f} × Size + {model.intercept_:.2f}')
print(f'\nInterpretation: Each additional sqm adds ${model.coef_[0]:.2f} to price')
print()

# =============================================================================
print("STEP 5: MAKE PREDICTIONS")
print("=" * 70)

# Predict on test set
y_pred = model.predict(X_test)

# Compare predictions with actual values
comparison = pd.DataFrame({
    'Actual Size': X_test.flatten(),
    'Predicted Price': y_pred,
    'Actual Price': y_test,
    'Error': y_test - y_pred
})

print('Predictions vs Actual:')
print(comparison.head(10))
print()

# =============================================================================
print("STEP 6: EVALUATE PERFORMANCE")
print("=" * 70)

# Calculate metrics
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print('📊 Model Performance Metrics:')
print(f'Mean Absolute Error (MAE):      ${mae:.2f}')
print(f'Root Mean Squared Error (RMSE): ${rmse:.2f}')
print(f'R² Score:                       {r2:.4f}')

print(f'\n💡 Interpretation:')
print(f'- On average, predictions are off by ${mae:.2f}')
print(f'- R² = {r2:.2%} of price variation is explained by size')
print()

# =============================================================================
print("STEP 7: VISUALIZE PREDICTIONS")
print("=" * 70)

# Plot: Actual vs Predicted
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Scatter plot with regression line
axes[0].scatter(data['Size (sqm)'], data['Price ($)'], alpha=0.6, label='Actual')

# Plot the regression line
x_line = np.linspace(data['Size (sqm)'].min(), data['Size (sqm)'].max(), 100).reshape(-1, 1)
y_line = model.predict(x_line)
axes[0].plot(x_line, y_line, 'r-', linewidth=2, label='Regression Line')

axes[0].set_xlabel('House Size (sqm)')
axes[0].set_ylabel('Price ($)')
axes[0].set_title('Actual Data and Fitted Line')
axes[0].legend()
axes[0].grid(True, alpha=0.3)

# Residual plot
residuals = y_test - y_pred
axes[1].scatter(y_pred, residuals, alpha=0.6)
axes[1].axhline(y=0, color='r', linestyle='--')
axes[1].set_xlabel('Predicted Price ($)')
axes[1].set_ylabel('Residuals ($)')
axes[1].set_title('Residual Plot')
axes[1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('07_regression_visualization.png', dpi=100, bbox_inches='tight')
print('✅ Saved: 07_regression_visualization.png')
plt.close()

# =============================================================================
print("\nSTEP 8: PREDICT FOR NEW HOUSES")
print("=" * 70)

# Predict prices for new houses
new_sizes = np.array([[100], [150], [200], [250]])
new_prices = model.predict(new_sizes)

print('Predictions for new houses:')
for size, price in zip(new_sizes.flatten(), new_prices):
    print(f'House size: {size:.0f} sqm → Predicted price: ${price:,.2f}')

# =============================================================================
print("\n" + "=" * 70)
print("SUMMARY: REGRESSION MODEL COMPLETE! 🏠")
print("=" * 70)
print("""
WHAT YOU LEARNED:
✅ Difference between classification and regression
✅ How to train a Linear Regression model
✅ Interpret model coefficients
✅ Make predictions on new data
✅ Evaluate with MAE, RMSE, R² metrics
✅ Visualize predictions

TRY THIS:
- Add more features (rooms, age, location)
- Try polynomial regression
- Use different datasets
- Build a house price predictor for your city!
""")

print("=" * 70)
print("Script completed successfully!")
print("=" * 70)
