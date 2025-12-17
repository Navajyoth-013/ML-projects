import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

print("=" * 60)
print("🤖 AI & MACHINE LEARNING FOR BEGINNERS - QUICK START")
print("=" * 60)

# 1. LOAD SAMPLE DATA
print("\n1️⃣  LOADING DATA...")
iris = load_iris()
X = iris.data
y = iris.target

print(f"   ✅ Loaded {len(X)} samples")
print(f"   ✅ {X.shape[1]} features")
print(f"   ✅ {len(np.unique(y))} classes")

# 2. SPLIT DATA
print("\n2️⃣  SPLITTING DATA (80% train, 20% test)...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(f"   ✅ Training: {len(X_train)} samples")
print(f"   ✅ Testing:  {len(X_test)} samples")

# 3. TRAIN MODEL
print("\n3️⃣  TRAINING MODEL...")
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)
print(f"   ✅ Model trained successfully!")

# 4. MAKE PREDICTIONS
print("\n4️⃣  MAKING PREDICTIONS...")
y_pred = model.predict(X_test)
print(f"   ✅ Predictions made for {len(y_pred)} test samples")

# 5. EVALUATE
print("\n5️⃣  EVALUATING PERFORMANCE...")
accuracy = accuracy_score(y_test, y_pred)
print(f"   ✅ Accuracy: {accuracy:.2%}")

# 6. PREDICT NEW DATA
print("\n6️⃣  PREDICTING NEW FLOWER...")
new_flower = [[5.5, 3.0, 4.5, 1.5]]
prediction = model.predict(new_flower)[0]
species_name = iris.target_names[prediction]
print(f"   ✅ Predicted species: {species_name}")

print("\n" + "=" * 60)
print("✨ YOUR FIRST ML MODEL IS COMPLETE! ✨")
print("=" * 60)
print("\nNext steps:")
print("1. Read: GETTING_STARTED.md")
print("2. Study: 01_Theory/ (4 modules)")
print("3. Practice: 02_Practical_Examples/ (3 notebooks)")
print("4. Build: 03_Projects/ (4 projects)")
print("\n🚀 Happy Learning!\n")
