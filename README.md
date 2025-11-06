
# 🏠 California Housing Price Prediction App

A **Machine Learning web application** built with **XGBoost** and **Streamlit** to predict the **median house value** of a California district using demographic and geographic features from the **California Housing Dataset** (derived from the 1990 U.S. Census).

---

## 📊 Project Overview

This project predicts housing prices based on 8 key features such as median income, average number of rooms, population, and geographical location (latitude/longitude).

The app provides an interactive **Streamlit interface** that allows users to:
- Input housing and demographic details.
- View the **predicted median house value** in USD.
- See the **geographical location** of their input on a live California map.
- (Optional) Use **Developer Mode** for testing exact dataset values.

---

## 🧠 Model Details

- **Algorithm:** XGBoost Regressor  
- **Training Dataset:** `sklearn.datasets.fetch_california_housing`  
- **Model Performance:**
  - R² (Train): 0.9767  
  - R² (Test): 0.9752  
  - MAE: 0.125  
  - RMSE: 0.180  

✅ Model shows **excellent generalization** — no overfitting or underfitting observed.

---

## 📚 Dataset Description

| Feature | Description |
|----------|-------------|
| `MedInc` | Median income (in $10,000s) |
| `HouseAge` | Median house age (years) |
| `AveRooms` | Average rooms per household |
| `AveBedrms` | Average bedrooms per household |
| `Population` | Population of the block group |
| `AveOccup` | Average household occupancy |
| `Latitude` | Block group latitude |
| `Longitude` | Block group longitude |
| **Target:** `MedHouseVal` | Median house value (in $100,000s) |

Dataset Source: [StatLib Repository - California Housing](https://www.dcc.fc.up.pt/~ltorgo/Regression/cal_housing.html)

---

## 🧰 Tech Stack

| Component | Technology |
|------------|-------------|
| **Language** | Python 3.x |
| **ML Framework** | Scikit-learn, XGBoost |
| **Web Framework** | Streamlit |
| **Model Persistence** | Joblib |
| **Visualization** | Matplotlib, Streamlit Map |

---

## 🚀 How to Run Locally

1. **Clone this repository**
   ```bash
   git clone https://github.com/<your-username>/california-housing-price-app.git
   cd california-housing-price-app
