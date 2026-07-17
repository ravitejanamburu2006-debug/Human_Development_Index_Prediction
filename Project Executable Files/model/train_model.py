"""
train_model.py
---------------
Human Development Index (HDI) Prediction - Model Training

Workflow:
 1. Import libraries
 2. Load dataset
 3. Data understanding & visualization (EDA)
 4. Data preprocessing (label encoding, null handling)
 5. Train/test split
 6. Fit Linear Regression model
 7. Evaluate (R-squared)
 8. Save model + label encoder as .pkl files
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")  # non-interactive backend for saving figures
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score
import pickle
import os

os.makedirs("../static/images", exist_ok=True)

# ---------------------------------------------------------
# 1. Load Dataset
# ---------------------------------------------------------
df = pd.read_csv("../data/HDI_Dataset.csv")
print("Dataset shape:", df.shape)
print(df.head())

# ---------------------------------------------------------
# 2. Data Understanding / Visualization (EDA)
# ---------------------------------------------------------
data1 = df.head(20)  # first 20 rows to avoid overcrowding plots

print("\nUnique countries:", df["Country"].nunique())

# Mean Years of Schooling vs HDI
plt.figure(figsize=(9, 5))
sns.stripplot(x="Mean_Years_Schooling", y="HDI_Score", data=data1)
plt.title("Mean Years of Schooling vs HDI Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../static/images/schooling_vs_hdi.png")
plt.close()

# Life Expectancy vs HDI
plt.figure(figsize=(9, 5))
sns.stripplot(x="Life_Expectancy", y="HDI_Score", data=data1)
plt.title("Life Expectancy vs HDI Score")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("../static/images/life_expectancy_vs_hdi.png")
plt.close()

# Correlation Heatmap
plt.figure(figsize=(8, 6))
numeric_df = df.select_dtypes(include=[np.number])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.savefig("../static/images/correlation_heatmap.png")
plt.close()

print("\nSaved EDA plots to static/images/")

# ---------------------------------------------------------
# 3. Data Preprocessing
# ---------------------------------------------------------
# Label encode Country so it can be used as a numeric model input
le_country = LabelEncoder()
df["Country_Encoded"] = le_country.fit_transform(df["Country"])

feature_cols = [
    "Country_Encoded",
    "Life_Expectancy",
    "Mean_Years_Schooling",
    "GNI_per_capita",
    "Internet_Users_Percent",
]
target_col = "HDI_Score"

X = df[feature_cols]
Y = df[target_col]

print("\nNull values before imputation:\n", X.isnull().sum())
X = X.fillna(X.mean())
print("\nNull values after imputation:\n", X.isnull().sum())

# ---------------------------------------------------------
# 4. Train / Test Split
# ---------------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.2, random_state=42
)

# ---------------------------------------------------------
# 5. Fit Linear Regression Model
# ---------------------------------------------------------
model = LinearRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)

# ---------------------------------------------------------
# 6. Evaluate Model
# ---------------------------------------------------------
r2 = r2_score(y_test, y_pred)
print(f"\nR-squared value: {r2:.4f}")

print("\nActual y_test values:\n", np.round(y_test.values, 3))
print("\nPredicted y_pred values:\n", np.round(y_pred, 3))

# Quick sanity test with a single row
sample = X_test.iloc[[0]]
sample_pred = model.predict(sample)
print(f"\nSample prediction: {sample_pred[0]:.3f}  (actual: {y_test.iloc[0]:.3f})")

# ---------------------------------------------------------
# 7. Save Model & Label Encoder (Pickle)
# ---------------------------------------------------------
with open("hdi_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("country_encoder.pkl", "wb") as f:
    pickle.dump(le_country, f)

print("\nSaved hdi_model.pkl and country_encoder.pkl")
