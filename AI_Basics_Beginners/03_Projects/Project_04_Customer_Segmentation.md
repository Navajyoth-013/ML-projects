# Project 4: Customer Segmentation (Clustering)

## 📝 Project Overview
Group customers based on their behavior using unsupervised learning.

**What you'll learn:**
- Unsupervised learning
- Clustering algorithms
- Business insights
- Feature engineering

## 📊 Dataset
Create or use real customer data with features like:
- Purchase frequency
- Average order value
- Customer lifetime value
- Last purchase date
- Product preferences
- Demographic information

## 🎯 Tasks

### Task 1: Data Exploration
- Load customer data
- Understand features
- Statistical summary
- Check missing values
- Visualize distributions

### Task 2: Data Preprocessing
- Handle missing values
- Remove duplicates
- Feature scaling
- Feature selection

### Task 3: Determine Optimal Clusters
Methods:
- **Elbow Method**
  - Fit K-means with k=1 to 10
  - Plot inertia vs k
  - Find "elbow" point

- **Silhouette Analysis**
  - Calculate silhouette score
  - Plot for each k

### Task 4: Apply Clustering
Algorithms to try:
- K-Means
- Hierarchical Clustering
- DBSCAN

### Task 5: Analyze Clusters
- Cluster characteristics
- Center points
- Cluster sizes
- Statistical profiles

### Task 6: Interpret Results
- What defines each segment?
- Business meaning
- Actionable insights

### Task 7: Visualizations
- Cluster scatter plots
- Cluster centers
- Feature means by cluster
- Dendrograms (hierarchical)

## 💻 Code Template

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

# Load data
customers = pd.read_csv('customer_data.csv')

# Preprocess
scaler = StandardScaler()
X_scaled = scaler.fit_transform(customers[features])

# Find optimal k
inertias = []
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42)
    kmeans.fit(X_scaled)
    inertias.append(kmeans.inertia_)

# Plot elbow
plt.plot(range(1, 11), inertias, 'bo-')
plt.xlabel('Number of Clusters')
plt.ylabel('Inertia')
plt.show()

# Apply K-means with optimal k
kmeans = KMeans(n_clusters=3, random_state=42)
customers['Segment'] = kmeans.fit_predict(X_scaled)

# Analyze
print(customers.groupby('Segment')[features].mean())
```

## 📊 Cluster Profiling

For each segment:
- Average purchase value
- Purchase frequency
- Retention rate
- Lifetime value
- Preferred products
- Demographics

## 🎨 Visualizations

- Elbow curve
- Silhouette plots
- 2D/3D scatter plots (PCA)
- Heatmap of cluster profiles
- Radar charts
- Box plots by segment

## 💼 Business Applications

- **Targeted Marketing:** Different strategies per segment
- **Product Recommendations:** Personalized for each segment
- **Pricing Strategy:** Different pricing for segments
- **Customer Service:** Segment-based support levels
- **Retention Programs:** Focus on valuable segments

## 🚀 Extensions

- Add more features
- Try deep learning clustering
- Time-based analysis
- Predict churn per segment
- Recommendation system

## 📈 Success Criteria

- Clear, distinct clusters
- Meaningful business insights
- Silhouette score > 0.5
- Actionable recommendations

## 📚 Concepts

- Unsupervised learning
- K-means algorithm
- Distance metrics
- Feature scaling importance
- Cluster evaluation metrics

---

Let's segment customers!
