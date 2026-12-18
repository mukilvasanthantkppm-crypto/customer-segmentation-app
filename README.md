 Customer Segmentation Analysis Using K-Means Clustering

 Project Overview

Customer Segmentation is a Machine Learning project that groups customers based on their income and spending behaviour using the K-Means Clustering algorithm.

This project uses Python and Scikit-learn to identify different customer groups. An interactive dashboard built with Streamlit allows users to explore customer segments, analyse patterns, and visualize results through interactive charts.

 Dataset

The project uses the Mall Customers Dataset.

Dataset Features

- CustomerID: Unique customer identification number.
- Gender: Customer gender.
- Age: Customer age.
- Annual Income (k$): Annual income of the customer.
- Spending Score (1-100): Spending score assigned to the customer.

Users can also upload their own CSV dataset through the dashboard.

 Project Workflow

1. Import the required Python libraries.
2. Load the customer dataset using Pandas.
3. Preview the dataset and check missing values.
4. Select numerical features for clustering.
5. Apply feature scaling using StandardScaler (optional).
6. Determine the optimal number of clusters using:
   - Elbow Method
   - Silhouette Score
7. Apply K-Means Clustering.
8. Visualize customer segments using interactive scatter plots.
9. Analyse segment profiles and customer distribution.
10. Download the segmented dataset as a CSV file.

 Customer Segments

K-Means Clustering divides customers into groups based on selected features.

The default configuration uses:

- Annual Income
- Spending Score
- Number of Clusters (K) = 5

Each customer is assigned to a segment based on the clustering results.

 Dashboard

The project includes an interactive Streamlit dashboard.

Key Performance Indicators

- Total Number of Customers
- Total Number of Columns
- Missing Values

Visualizations

1. Elbow Method: Helps identify a suitable number of clusters.
2. Silhouette Score: Evaluates clustering quality.
3. Customer Segmentation Scatter Plot: Displays customers according to their assigned segments.
4. Segment Share Pie Chart: Shows the distribution of customers across segments.
5. Average Segment Comparison: Compares numerical features across customer segments.
6. Gender Distribution: Displays gender distribution across segments when the dataset contains Gender or Genre.

 Dashboard Preview

The interactive dashboard provides:

- Dataset preview
- Feature selection
- Cluster number selection
- Feature standardization option
- Interactive visualizations
- Segment profile analysis
- CSV download option

 Technologies Used

Technology| Purpose
Python| Programming Language
Pandas| Data Processing
Streamlit| Interactive Dashboard
Plotly| Data Visualization
Scikit-learn| Machine Learning
K-Means| Clustering Algorithm
StandardScaler| Feature Scaling

 Project Structure

Customer-Segmentation/
│
├── app.py
├── Mall_Customers.csv
├── requirements.txt
└── README.md

 Run Locally

Step 1: Clone the Repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the Project Folder

cd Customer-Segmentation

Step 3: Install Required Libraries

pip install -r requirements.txt

Step 4: Run the Application

streamlit run app.py

The application will open in your browser.

 Requirements

Create a "requirements.txt" file containing:

pandas
plotly
streamlit
scikit-learn

 Future Enhancements

- Add more customer behaviour features.
- Improve cluster optimization.
- Add advanced customer analytics.
- Include additional interactive visualizations.
- Deploy the application online.

 Author

Project: Customer Segmentation Analysis Using K-Means Clustering

Domain: Machine Learning / Data Science

---

 If you find this project useful, consider giving the repository a star!
