# 💰 Salary Prediction using Polynomial Regression

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Scikit-learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange?logo=scikitlearn)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)
![License](https://img.shields.io/badge/License-Educational-success)

---

## 📌 Project Overview

This project predicts employee salaries based on their **Position Level** using the **Polynomial Regression** Machine Learning algorithm.

Unlike Linear Regression, Polynomial Regression is capable of modeling **non-linear relationships**, making it more suitable for accurately predicting salaries from position levels.

---

## 🎯 Objective

The objective of this project is to develop a **Polynomial Regression model (Degree = 4)** that predicts employee salaries based on their position level and demonstrates why Polynomial Regression performs better than Linear Regression for non-linear datasets.

---

## 📂 Dataset

**Dataset Name:** Position Salaries Dataset

**Kaggle Link:**

🔗 https://www.kaggle.com/datasets/akram24/position-salaries

> **Note:** The dataset is **not included** in this repository. Please download it directly from Kaggle.

---

## 💻 Technologies Used

- 🐍 Python
- 🤖 Machine Learning
- 📈 Polynomial Regression
- 📊 Data Visualization
- 🧮 NumPy
- 🐼 Pandas
- 📉 Matplotlib
- 🎨 Seaborn
- ⚙️ Scikit-learn

---

## 🛠️ Libraries Used

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

---

## ⚙️ Methodology

The project follows a complete Machine Learning workflow:

1. 📥 Data Collection
2. 🔍 Data Exploration
3. 📊 Exploratory Data Analysis (EDA)
4. 🧹 Data Cleaning
5. ✅ Handling Missing Values
6. 🎯 Feature Selection
7. 🔢 Polynomial Feature Generation (Degree = 4)
8. 🤖 Model Training using Polynomial Regression
9. 💰 Salary Prediction
10. 📈 Model Evaluation
11. 📉 Data Visualization

---

## 📊 Results

The Polynomial Regression model achieved the following performance:

| Metric | Value |
|--------|-------:|
| 📈 R² Score | **0.9974** |
| 📉 Mean Absolute Error (MAE) | **12681.82** |
| 📉 Mean Squared Error (MSE) | **210343822.84** |
| 📉 Root Mean Squared Error (RMSE) | **14503.23** |

### 💰 Salary Prediction

**Predicted Salary for Position Level = 6.5**

# ₹158,862.45

---

## 📈 Visualizations

### 1️⃣ Salary Distribution

![Salary Distribution](images/salary_distribution.png)

The histogram illustrates the distribution of employee salaries within the dataset.

---

### 2️⃣ Linear Regression

![Linear Regression](images/linear_regression.png)

The Linear Regression model attempts to fit a straight line through the data. Since the relationship between Position Level and Salary is non-linear, it fails to accurately capture the trend.

---

### 3️⃣ Polynomial Regression

![Polynomial Regression](images/polynomial_regression.png)

The Polynomial Regression model (Degree = 4) successfully captures the non-linear relationship between Position Level and Salary, resulting in a much better fit.

---

## ✅ Conclusion

This project demonstrates that **Polynomial Regression** is significantly more effective than Linear Regression for modeling non-linear relationships.

The trained model achieved an impressive **R² Score of 0.9974**, indicating an excellent fit to the dataset.

It can accurately estimate salaries for intermediate position levels and serves as a simple yet powerful example of non-linear regression in Machine Learning.

---

## 📁 Repository Structure

```text
Salary-Prediction-Polynomial-Regression
│
├── images/
│   ├── salary_distribution.png
│   ├── linear_regression.png
│   └── polynomial_regression.png
│
├── Assignment-3.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## 👨‍💻 Author

**Bulbul Chouhan**

🎓 Integrated M.Tech in Artificial Intelligence

🏫 VIT Bhopal University

---

## ⭐ Support

If you found this project helpful, please consider giving it a **⭐ Star** on GitHub.

Your support and feedback are greatly appreciated!

---

### 🚀 Happy Learning!

⭐ If you found this repository useful, don't forget to **Star** it.

Made with ❤️ by **Bulbul Chouhan**