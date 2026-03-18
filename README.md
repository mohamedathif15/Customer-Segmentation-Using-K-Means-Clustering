# Customer Segmentation Using K-Means Clustering

A machine learning project that segments mall customers into distinct groups based on **Annual Income**, **Spending Score**, **Age**, and **Gender** using the K-Means clustering algorithm. Includes two Jupyter Notebooks for analysis and a Streamlit web app for interactive visualization.

---

## 🗂️ Project Structure

```
Customer Segmentation Using K-Means Clustering/
│
├── notebook/
│   ├── data/
│   │   └── Mall_Customers.csv
│   ├── Customer Segmentation using K-Means Clustering.ipynb       # Basic Analysis
│   └── Customer Segmentation using K-Means Clustering_2.ipynb    # Advanced Analysis
│
├── ui/
│   └── app.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 📓 Notebooks Overview

### Notebook 1 — Basic K-Means Clustering
- Import dependencies
- Load and explore `Mall_Customers.csv`
- Check shape, info, and missing values
- Select **Annual Income** and **Spending Score** as features
- Use **Elbow Method (WCSS)** to find optimal clusters → **5 clusters**
- Train K-Means model
- Visualize 5 customer segments with color-coded scatter plot

### Notebook 2 — Advanced Analysis
- Correlation analysis of all features
- **Annual Income distribution** plot (most customers earn 50K–85K)
- **Age distribution** plot
- **Gender analysis** bar chart
- 3D cluster visualization using `mpl_toolkits`

---

## 📌 Features

- Exploratory Data Analysis (EDA) on mall customer data
- Elbow Method to determine optimal number of clusters
- K-Means Clustering to segment customers into 5 groups
- Distribution and gender analysis
- 3D cluster visualization
- Interactive Streamlit web app

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.12 | Core language |
| Pandas | Data loading and analysis |
| NumPy | Numerical operations |
| Matplotlib | Plotting and visualization |
| Seaborn | Statistical plots |
| Scikit-learn | K-Means clustering |
| Streamlit | Web app UI |

---

## 📊 Dataset

- **File:** `Mall_Customers.csv`
- **Rows:** 200 customers
- **Columns:** CustomerID, Genre, Age, Annual Income (k$), Spending Score (1–100)

---

## ⚙️ How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/mohamedathif15/Customer-Segmentation-Using-K-Means-Clustering.git
cd Customer-Segmentation-Using-K-Means-Clustering
```

### 2. Create and activate virtual environment
```bash
python -m venv .venv

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit app
```bash
streamlit run ui/app.py
```

Open `http://localhost:8501` in your browser.

### 5. Run Jupyter Notebooks (optional)
```bash
jupyter notebook
```
Then open either notebook from the `notebook/` folder.

---

## 🔍 How K-Means Works Here

1. Load customer data from CSV
2. Select features — Annual Income & Spending Score
3. Run Elbow Method for K values 1 to 10
4. Optimal K = **5**
5. Train K-Means with 5 clusters
6. Plot each cluster in a different color with centroids marked

---

## 👨‍💻 Author

**Mohamed Athif**  
GitHub: [@mohamedathif15](https://github.com/mohamedathif15)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).