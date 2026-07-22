# ==========================================================
# Salary Prediction using Polynomial Regression
# Assignment - 3
# ==========================================================

# Import Libraries

import pandas as pd
import numpy as np

print("=" * 60)
print("Position Salaries Dataset Loaded Successfully")
print("=" * 60)

# Load Dataset

df = pd.read_csv("dataset/Position_Salaries.csv")

# Display First Five Records

print("\nFirst Five Records:")
print(df.head())

# Dataset Information

print("\nDataset Information:")
print(df.info())

# Dataset Shape

print("\nDataset Shape:")
print(df.shape)

# Statistical Summary

print("\nStatistical Summary:")
print(df.describe())

# Missing Values

print("\nMissing Values:")
print(df.isnull().sum())
# ============================================================
# Data Preprocessing
# ============================================================

print("\n============================================================")
print("Data Preprocessing")
print("============================================================")

# Independent Variable
X = df[['Level']]

# Dependent Variable
y = df['Salary']

print("\nFeature Matrix (X)")
print(X)

print("\nTarget Variable (y)")
print(y)

print("\nShape of X :", X.shape)
print("Shape of y :", y.shape)
# ============================================================
# Polynomial Regression Model
# ============================================================

print("\n============================================================")
print("Training Polynomial Regression Model")
print("============================================================")

from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

# Create Polynomial Features
poly = PolynomialFeatures(degree=4)

X_poly = poly.fit_transform(X)

print("\nPolynomial Features Shape:")
print(X_poly.shape)

# Train Model
model = LinearRegression()

model.fit(X_poly, y)

print("\nModel Training Completed Successfully!")
# ============================================================
# Data Visualization
# ============================================================

print("\n============================================================")
print("Creating Graphs")
print("============================================================")

import matplotlib.pyplot as plt
import seaborn as sns

# Salary Distribution
plt.figure(figsize=(8,5))

sns.histplot(df["Salary"], bins=8, kde=True)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("images/salary_distribution.png")

plt.show()

# ------------------------------------------------------------

# Linear Regression Model

linear_model = LinearRegression()

linear_model.fit(X, y)

plt.figure(figsize=(8,5))

plt.scatter(X, y, color="red")

plt.plot(X, linear_model.predict(X), color="blue")

plt.title("Linear Regression")

plt.xlabel("Position Level")

plt.ylabel("Salary")

plt.savefig("images/linear_regression.png")

plt.show()

# ------------------------------------------------------------

# Polynomial Regression Curve

X_grid = np.arange(1, 10.1, 0.1).reshape(-1, 1)

plt.figure(figsize=(8,5))

plt.scatter(X, y, color="red")

plt.plot(
    X_grid,
    model.predict(poly.transform(X_grid)),
    color="blue"
)

plt.title("Polynomial Regression (Degree = 4)")

plt.xlabel("Position Level")

plt.ylabel("Salary")

plt.savefig("images/polynomial_regression.png")

plt.show()

print("\nGraphs Saved Successfully!")
# ============================================================
# Salary Prediction
# ============================================================

print("\n============================================================")
print("Salary Prediction")
print("============================================================")

level = 6.5

level_df = pd.DataFrame({"Level": [level]})
predicted_salary = model.predict(poly.transform(level_df))

print(f"\nPredicted Salary for Level {level} : ₹{predicted_salary[0]:,.2f}")
# ============================================================
# Model Evaluation
# ============================================================

print("\n============================================================")
print("Model Evaluation")
print("============================================================")

from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

y_pred = model.predict(X_poly)

r2 = r2_score(y, y_pred)
mae = mean_absolute_error(y, y_pred)
mse = mean_squared_error(y, y_pred)
rmse = np.sqrt(mse)

print(f"R2 Score : {r2:.4f}")
print(f"Mean Absolute Error : {mae:.2f}")
print(f"Mean Squared Error : {mse:.2f}")
print(f"Root Mean Squared Error : {rmse:.2f}")