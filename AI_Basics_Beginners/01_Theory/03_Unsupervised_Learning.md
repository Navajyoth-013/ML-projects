# 3. Unsupervised Learning - Finding Hidden Patterns

## 🔍 What is Unsupervised Learning?

Unsupervised learning means learning from **unlabeled data**. There are no correct answers!

**Goal:** Discover hidden patterns, structures, or groupings in data.

**Analogy:** You give a baby objects of different types. Without being told, the baby naturally groups similar objects together. That's unsupervised learning!

## 🎯 Main Tasks in Unsupervised Learning

### 1. Clustering
Group similar data points together

### 2. Dimensionality Reduction
Reduce number of features while keeping important information

### 3. Anomaly Detection
Find unusual or suspicious data points

### 4. Association Rule Learning
Find relationships between variables

## 🧮 Clustering Algorithms

### What is Clustering?
Finding natural groups in data without being told what groups exist.

**Visual Example:**
```
Before Clustering          After Clustering (K=3)
  x x x x x                 Group 1: x x x
  x x   x x                 Group 2: x x
       y y y                Group 3: y y y
      y y y y
```

### K-Means Clustering

**How it works:**
1. Choose K (number of groups)
2. Place K random centers
3. Assign each point to nearest center
4. Move centers to middle of assigned points
5. Repeat until centers don't move

**Simple Analogy:** School buses trying to find best stops

**Code Example:**
```python
from sklearn.cluster import KMeans

# Create model with 3 groups
kmeans = KMeans(n_clusters=3)

# Fit to data
kmeans.fit(data)

# Get group assignments
labels = kmeans.labels_  # Which group each point belongs to
```

**Best for:** 
- Round-shaped clusters
- When you know number of clusters

**Pros:** Simple, fast
**Cons:** Must specify K in advance

### Hierarchical Clustering

**How it works:**
1. Start: Each point is its own group
2. Find two closest groups
3. Merge them
4. Repeat until one big group
5. You choose where to cut the tree

**Visual:**
```
        +---------+
        |         |
      +-+--+    +-+-+
      |    |    |   |
      x1  x2   x3  x4
```

**Best for:**
- When number of clusters unknown
- Want to see hierarchy

**Pros:** No need to specify K
**Cons:** Slower, creates trees

### DBSCAN

**How it works:**
1. Find dense regions of points
2. Group nearby points
3. Isolate sparse points as outliers

**Best for:**
- Irregular shaped clusters
- Finding outliers
- Unknown number of clusters

**Pros:** Handles any shape, finds outliers
**Cons:** Sensitive to parameters

### Gaussian Mixture Models (GMM)

**Concept:** Assume clusters are normal distributions

**Best for:** Soft clustering (probabilities of belonging)

**Pros:** Probabilistic, flexible
**Cons:** More complex

## 📉 Dimensionality Reduction

### Why Reduce Dimensions?

**Problem:**
- Many features slow down algorithms
- Some features are redundant
- Hard to visualize high-dimensional data

**Solution:** Keep important info, remove less important features

### Principal Component Analysis (PCA)

**Concept:** Find new directions that capture most variation

**Analogy:** Shining a light from different angles to see data's true shape

**Example:**
```
Original: 100 features (dimensions)
         ↓
         PCA
         ↓
Result: 10 features (99% of information kept)
```

**Process:**
1. Find direction with most variation
2. Find next perpendicular direction with most variation
3. Repeat until enough variation captured

**Benefits:**
- Visualization (reduce to 2-3 dimensions)
- Faster training
- Remove noise
- Reduce storage

**Code Example:**
```python
from sklearn.decomposition import PCA

# Reduce to 2 dimensions
pca = PCA(n_components=2)
reduced_data = pca.fit_transform(data)

# See how much variance each component explains
print(pca.explained_variance_ratio_)
```

## 🎲 Anomaly Detection

### Finding Unusual Data Points

**Examples:**
- Fraud in credit card transactions
- Equipment failure
- Disease in medical data
- Spam in emails

### Methods

**Statistical Approach:**
- Find points far from mean
- Use standard deviation

**Isolation Forest:**
- Trees isolate anomalies
- Anomalies are easier to isolate

**Local Outlier Factor (LOF):**
- Compare local density to neighbors
- Anomalies have lower density

**One-Class SVM:**
- Learn boundary of normal data
- Anomalies outside boundary

## 🔗 Association Rule Learning

### Finding Relationships

**Example:** Market Basket Analysis
```
People who buy bread also buy milk 85% of the time
People who buy diapers also buy beer
```

### Key Metrics

**Support:** How often rule occurs
```
Bread ∩ Milk / Total transactions = 10%
```

**Confidence:** How often consequent happens given antecedent
```
Milk | Bread = 85% (85% of bread buyers buy milk)
```

**Lift:** How much more likely together than separately
```
Lift = 2.5 means 2.5x more likely together
```

## 📊 Evaluating Unsupervised Learning

Since there are no labels, evaluation is harder!

### Internal Evaluation
- **Silhouette Score:** How well separated are clusters? (-1 to 1)
- **Davies-Bouldin Index:** Cluster separation quality
- **Inertia:** How tight are clusters? (for K-means)

### External Evaluation
- **Purity:** If we know some true labels, how pure are clusters?
- **Homogeneity:** Do clusters contain only one class?

### Visual Inspection
- Plot clusters
- Do they make intuitive sense?

## 🎯 Applications of Unsupervised Learning

### Customer Segmentation
Group customers for targeted marketing
```
Segment 1: High spenders
Segment 2: Occasional buyers
Segment 3: Price-sensitive customers
```

### Product Recommendations
Find similar products or customers

### Fraud Detection
Find unusual transactions

### Image Compression
Reduce image size using PCA

### Text Analysis
Group similar documents or find topics

### Gene Sequencing
Group similar DNA sequences

## ⚠️ Challenges

### Determining Optimal Number of Clusters
- Elbow method
- Silhouette analysis
- Domain knowledge

### Handling High Dimensions
- Curse of dimensionality
- PCA or other reduction

### Evaluating Results
- No ground truth
- Need domain expertise
- Multiple valid solutions

## 📋 Unsupervised vs Supervised

| Aspect | Supervised | Unsupervised |
|--------|-----------|--------------|
| **Data** | Labeled | Unlabeled |
| **Goal** | Predict | Discover patterns |
| **Evaluation** | Easy (compare with labels) | Hard (no labels) |
| **Use Cases** | Classification, Regression | Clustering, Reduction |
| **Examples** | Spam detection, Price prediction | Customer segmentation, Anomaly detection |

## 💡 Key Takeaways

✅ Unsupervised learning finds hidden patterns
✅ Clustering groups similar data points
✅ Dimensionality reduction simplifies data
✅ Anomaly detection finds unusual points
✅ Evaluation is harder without labels
✅ Choose algorithm based on problem

---

Next: Let's explore Neural Networks and Deep Learning!
