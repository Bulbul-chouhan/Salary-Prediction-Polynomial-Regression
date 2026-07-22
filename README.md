# Salary Prediction using Polynomial Regression

## Project Overview

This project predicts employee salaries based on their position level using the **Polynomial Regression** machine learning algorithm. Since the relationship between position level and salary is non-linear, Polynomial Regression is used to model the data more accurately than Linear Regression.

---

# Objective

To develop a Polynomial Regression model that predicts employee salaries based on their position level and demonstrates the difference between Linear Regression and Polynomial Regression.

---

# Dataset Link

**Dataset:** Position Salaries Dataset

**Kaggle Link:**

https://www.kaggle.com/datasets/akram24/position-salaries

**Note:** The dataset is **not included** in this repository. Please download it from the Kaggle link above.

---

# Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

---

# Methodology

The project follows the complete Machine Learning workflow:

1. Data Collection
2. Data Exploration
3. Exploratory Data Analysis (EDA)
4. Data Cleaning
5. Handling Missing Values
6. Feature Selection
7. Polynomial Feature Generation (Degree = 4)
8. Polynomial Regression Model Training
9. Salary Prediction
10. Model Evaluation
11. Data Visualization

---

# Results

The Polynomial Regression model achieved the following performance:

| Metric | Value |
|---------|--------|
| R² Score | **0.9974** |
| Mean Absolute Error (MAE) | **12681.82** |
| Mean Squared Error (MSE) | **210343822.84** |
| Root Mean Squared Error (RMSE) | **14503.23** |

### Salary Prediction

**Predicted Salary for Position Level = 6.5**

**₹158,862.45**

---

# Visualizations

## 1. Salary Distribution

![Salary Distribution](images/salary_distribution.png)

The histogram shows the distribution of salaries in the dataset.

---

## 2. Linear Regression Fit

![Linear Regression](images/linear_regression.png)

The blue line represents the Linear Regression model. It cannot accurately capture the non-linear relationship between position level and salary.

---

## 3. Polynomial Regression Fit

![Polynomial Regression](images/polynomial_regression.png)

The Polynomial Regression model (Degree = 4) fits the data much better by capturing the non-linear relationship between position level and salary.
# Conclusion

The Polynomial Regression model successfully captures the non-linear relationship between position level and salary.

Compared to Linear Regression, Polynomial Regression provides a significantly better fit for the dataset, achieving an **R² Score of 0.9974**. The model can accurately estimate salaries for intermediate position levels and demonstrates the effectiveness of Polynomial Regression for non-linear prediction problems.

---

# Repository Structure

```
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

# Author

**Bulbul Chouhan**

Integrated M.Tech in Artificial Intelligence

VIT Bhopal University