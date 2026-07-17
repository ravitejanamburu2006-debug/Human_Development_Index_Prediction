"""
generate_dataset.py
--------------------
Generates a realistic synthetic dataset (HDI_Dataset.csv) of 150 countries
with the four core Human Development Index (HDI) indicators:

    - Life Expectancy at Birth (years)
    - Mean Years of Schooling (years)
    - Expected Years of Schooling (years)
    - Gross National Income (GNI) per capita (PPP $)
    - Number of Internet Users (%)

The HDI score is then computed using the official UNDP methodology:

    LEI  = (LifeExpectancy - 20) / (85 - 20)
    MYSI = MeanYearsSchooling / 15
    EYSI = ExpectedYearsSchooling / 18
    EI   = (MYSI + EYSI) / 2
    III  = (ln(GNIpc) - ln(100)) / (ln(75000) - ln(100))
    HDI  = (LEI * EI * III) ** (1/3)

Countries are then classified into 4 HDI tiers using UNDP thresholds:
    Very High : HDI >= 0.800
    High      : 0.700 <= HDI < 0.800
    Medium    : 0.550 <= HDI < 0.700
    Low       : HDI < 0.550
"""

import numpy as np
import pandas as pd

np.random.seed(42)

# Countries grouped roughly by real-world development tier so that the
# generated feature values (and resulting HDI) are realistic.
very_high = ["Switzerland", "Norway", "Iceland", "Australia", "Germany",
             "Sweden", "Ireland", "Singapore", "Netherlands", "Denmark",
             "Finland", "United Kingdom", "Belgium", "New Zealand", "Canada",
             "United States", "Japan", "South Korea", "France", "Israel",
             "Austria", "Luxembourg", "Spain", "Italy", "Slovenia"]

high = ["Poland", "Chile", "Croatia", "Argentina", "Hungary", "Saudi Arabia",
        "Bahrain", "Portugal", "Russia", "Romania", "Kazakhstan", "Turkey",
        "Malaysia", "Mauritius", "Serbia", "Bulgaria", "Thailand", "China",
        "Georgia", "Iran", "Brazil", "Mexico", "Colombia", "Ukraine", "Peru"]

medium = ["India", "Indonesia", "Vietnam", "Philippines", "Egypt", "Morocco",
          "Bangladesh", "South Africa", "Bhutan", "Kenya", "Ghana", "Nepal",
          "Cambodia", "Myanmar", "Laos", "Guatemala", "Honduras", "Namibia",
          "Iraq", "Jordan", "Tunisia", "Algeria", "Botswana", "Eswatini",
          "Zambia", "Nicaragua"]

low = ["Niger", "Chad", "South Sudan", "Central African Republic", "Mali",
       "Burundi", "Burkina Faso", "Mozambique", "Sierra Leone", "Yemen",
       "Guinea", "Afghanistan", "Ethiopia", "Malawi", "Congo (DRC)",
       "Liberia", "Madagascar", "Sudan", "Haiti", "Rwanda", "Uganda",
       "Nigeria", "Senegal", "Togo", "Gambia"]

tiers = {
    "Very High": (very_high, dict(le=(76, 84), mys=(11, 14.5), eys=(15, 19), gni=(35000, 90000))),
    "High":      (high,      dict(le=(70, 78), mys=(8, 11.5),  eys=(12, 16), gni=(11000, 35000))),
    "Medium":    (medium,    dict(le=(62, 71), mys=(4.5, 8.5), eys=(9, 13),  gni=(2500, 12000))),
    "Low":       (low,       dict(le=(50, 63), mys=(1.5, 5),   eys=(5, 10),  gni=(500, 3200))),
}

rows = []
for tier_name, (countries, ranges) in tiers.items():
    for country in countries:
        le = np.random.uniform(*ranges["le"])
        mys = np.random.uniform(*ranges["mys"])
        eys = np.random.uniform(*ranges["eys"])
        gni = np.random.uniform(*ranges["gni"])
        # Internet users (%) roughly correlated with development tier, plus noise
        base_internet = {"Very High": 88, "High": 70, "Medium": 45, "Low": 20}[tier_name]
        internet_users = np.clip(np.random.normal(base_internet, 10), 3, 99)

        rows.append({
            "Country": country,
            "Life_Expectancy": round(le, 1),
            "Mean_Years_Schooling": round(mys, 1),
            "Expected_Years_Schooling": round(eys, 1),
            "GNI_per_capita": round(gni, 0),
            "Internet_Users_Percent": round(internet_users, 1),
        })

df = pd.DataFrame(rows)

# ---- Compute HDI using the official UNDP formula ----
LEI = (df["Life_Expectancy"] - 20) / (85 - 20)
MYSI = df["Mean_Years_Schooling"] / 15
EYSI = df["Expected_Years_Schooling"] / 18
EI = (MYSI + EYSI) / 2
III = (np.log(df["GNI_per_capita"]) - np.log(100)) / (np.log(75000) - np.log(100))

HDI = (LEI.clip(0, 1) * EI.clip(0, 1) * III.clip(0, 1)) ** (1 / 3)
df["HDI_Score"] = HDI.round(3)

# ---- Classify into HDI tiers ----
def classify(hdi):
    if hdi >= 0.800:
        return "Very High"
    elif hdi >= 0.700:
        return "High"
    elif hdi >= 0.550:
        return "Medium"
    else:
        return "Low"

df["HDI_Category"] = df["HDI_Score"].apply(classify)

# Shuffle rows so tiers aren't grouped together in the CSV
df = df.sample(frac=1, random_state=42).reset_index(drop=True)

# Introduce a few missing values (as real-world datasets typically have),
# handled later during preprocessing with mean imputation
for col in ["Life_Expectancy", "Mean_Years_Schooling", "GNI_per_capita", "Internet_Users_Percent"]:
    idx = np.random.choice(df.index, size=3, replace=False)
    df.loc[idx, col] = np.nan

df.to_csv("HDI_Dataset.csv", index=False)
print("Saved HDI_Dataset.csv with shape:", df.shape)
print(df["HDI_Category"].value_counts())
