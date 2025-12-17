# 2. Supervised Learning - Classification & Regression

## 📚 What is Supervised Learning?

Supervised learning means learning from **labeled examples**. Each example has:
- **Input features** (characteristics)
- **Target/Label** (the answer)

**Goal:** Learn to predict the target for new, unseen data.

## 🏷️ Classification vs Regression

### Classification
**Predicting Categories** (discrete values)

**What it answers:** "Which group does this belong to?"

**Examples:**
- Email: Spam or Not Spam?
- Image: Cat, Dog, or Bird?
- Medical: Disease present or not?
- Credit: Approve or Reject loan?

**Output:** One of several fixed categories

### Regression
**Predicting Numbers** (continuous values)

**What it answers:** "What is the value?"

**Examples:**
- House prices
- Stock prices
- Temperature tomorrow
- Student exam score

**Output:** A numerical value

## 🤖 Common Supervised Learning Algorithms

### For Classification

#### 1. **Logistic Regression**
Despite the name, it's used for classification!

**Simple Explanation:**
- Calculates probability that something belongs to a class
- Threshold (usually 0.5) decides the category

**Best for:** Binary classification (2 categories)

**Pros:** Simple, fast, interpretable
**Cons:** Works best for linear separable data

#### 2. **Decision Trees**
Like a flowchart of yes/no questions

```
              Is temperature > 20?
             /                    \
           Yes                      No
          /                           \
     Is it sunny?              Stay inside
    /            \
  Yes            No
  /               \
Play             Watch TV
```

**Best for:** Non-linear patterns, easy to understand

**Pros:** Interpretable, handles non-linear data
**Cons:** Can overfit

#### 3. **Random Forest**
Multiple decision trees voting together

**Idea:** One tree might be wrong, but many trees are likely correct

**Best for:** Complex patterns

**Pros:** Very accurate, handles non-linear data
**Cons:** Slower, less interpretable

#### 4. **Naive Bayes**
Uses probability to classify

**Based on:** If we know certain features, what's the probability of each class?

**Best for:** Text classification, spam detection

**Pros:** Fast, works well with limited data
**Cons:** Assumes features are independent

#### 5. **Support Vector Machine (SVM)**
Finds the best line/plane that separates classes

**Visual:** Imagine drawing a line to separate red and blue dots

**Best for:** Binary and multi-class problems

**Pros:** Effective in high dimensions
**Cons:** Slower for large datasets

#### 6. **K-Nearest Neighbors (KNN)**
"Tell me your neighbors, I'll tell you who you are"

**Logic:** Look at K nearest neighbors and vote

```
If 5 nearest neighbors: 4 are Cat, 1 is Dog
→ Classify as Cat
```

**Best for:** When local patterns matter

**Pros:** Simple, no training phase
**Cons:** Slow for large data, needs good features

### For Regression

#### 1. **Linear Regression**
Fits a straight line through the data

```
Price
  |     *
  |   *
  | *
  |____________ Area
```

**Equation:** Price = m × Area + b

**Best for:** Linear relationships

**Pros:** Simple, interpretable
**Cons:** Only works for linear data

#### 2. **Polynomial Regression**
Fits a curved line through data

**Equation:** Price = a×Area² + b×Area + c

**Best for:** Curved relationships

**Pros:** More flexible than linear
**Cons:** Can overfit

#### 3. **Decision Trees for Regression**
Predicts average value in each region

**Best for:** Non-linear patterns

**Pros:** Handles non-linear relationships
**Cons:** Can overfit

#### 4. **Random Forest for Regression**
Multiple trees predicting and averaging

**Best for:** Complex patterns

**Pros:** Very accurate, robust
**Cons:** Less interpretable

## 📊 How Supervised Learning Works - Step by Step

### Step 1: Collect Labeled Data
```
[Feature1, Feature2, ..., Label]
[5.1,      3.5,      ...  "Iris-setosa"]
[7.0,      3.2,      ...  "Iris-virginica"]
```

### Step 2: Split Data
- **Training set** (70-80%): To teach the model
- **Test set** (20-30%): To evaluate performance

### Step 3: Train Model
Model learns patterns from training data

### Step 4: Make Predictions
Use trained model on test data

### Step 5: Evaluate
Compare predictions with actual values

## 📈 Evaluation Metrics

### For Classification

**Accuracy:** % of correct predictions
```
Accuracy = Correct Predictions / Total Predictions
```

**Precision:** Of predicted positives, how many were correct?
```
When we predict "Yes", how often are we right?
```

**Recall:** Of actual positives, how many did we find?
```
Out of all "Yes" cases, how many did we catch?
```

### For Regression

**Mean Absolute Error (MAE):** Average difference from actual
```
How far off are we on average?
```

**Root Mean Squared Error (RMSE):** Penalizes larger errors
```
Same as MAE but emphasizes big mistakes
```

**R² Score:** % of variance explained (0 to 1)
```
1.0 = Perfect
0.5 = Half as good as perfect
```

## 🎯 Choosing the Right Algorithm

| Problem | Algorithm | Why |
|---------|-----------|-----|
| Email spam | Naive Bayes | Fast, good for text |
| House price | Linear Regression | Simple, clear relationship |
| Customer groups | KNN | Works well with local patterns |
| Complex non-linear | Random Forest | Handles complexity well |
| Medical diagnosis | SVM | Works well in high dimensions |

## ⚠️ Common Pitfalls

### Overfitting
Model memorizes training data but fails on new data

**Solution:** Use test set, regularization, simpler models

### Underfitting
Model too simple, fails even on training data

**Solution:** Use more complex models, add features

### Data Imbalance
One class has many more examples than others

**Solution:** Resampling, different weights

### Poor Features
Bad input features → bad predictions

**Solution:** Feature engineering, select important features

## 💡 Key Takeaways

✅ Supervised learning needs labeled data
✅ Classification predicts categories
✅ Regression predicts numbers
✅ Choose algorithm based on problem
✅ Always test on unseen data
✅ Watch out for overfitting

---

Next: Let's build our first classifier!
