# 🏠 House Price Forecasting

A Machine Learning web application built with **Streamlit** that predicts house prices based on property characteristics such as the number of bedrooms, bathrooms, living area, house condition, and nearby schools.

## 📌 Project Overview

This project demonstrates an end-to-end machine learning workflow:

- Data preprocessing
- Model training
- Model serialization using Joblib
- Interactive web application using Streamlit
- Real-time house price prediction

---

## 🚀 Features

- Predict house prices instantly
- User-friendly Streamlit interface
- Machine Learning model deployment
- Clean and responsive UI
- Displays predicted house price in Indian Rupees (INR)

---

## 📂 Project Structure

```
House Price Forecasting/
│
├── app.py                         # Streamlit application
├── model.pkl                      # Trained Machine Learning model
├── House Price India.csv          # Dataset
├── House_Price_Forecasting.ipynb  # Model training notebook
├── README.md
└── requirements.txt
```

---

## 📊 Input Features

The application predicts the house price using the following features:

| Feature | Description |
|----------|-------------|
| Bedrooms | Number of bedrooms |
| Bathrooms | Number of bathrooms |
| Living Area | Total living area (square feet) |
| Condition | Overall house condition |
| Nearby Schools | Number of schools near the property |

---

## 🧠 Machine Learning Workflow

1. Load the housing dataset
2. Perform data preprocessing
3. Train the regression model
4. Save the trained model using Joblib
5. Load the model inside the Streamlit application
6. Predict house prices from user inputs

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/ozandx/house-price-forecasting.git
```

### 2. Navigate to the project folder

```bash
cd house-price-forecasting
```

### 3. Create a virtual environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**macOS/Linux**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🛠 Technologies Used

- Python
- Streamlit
- NumPy
- Pandas
- Scikit-learn
- Joblib
- Jupyter Notebook

---

## 📷 Application Preview

The application allows users to:

- Enter house details
- Click **Predict**
- View the estimated house price instantly

Example output:

```
Predicted House Price

₹ 5,432,145.27
```

---

## 📄 License

This project is licensed under the MIT License.#
