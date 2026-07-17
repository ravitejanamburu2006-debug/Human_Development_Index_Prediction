"""
app.py
------
Flask web application for the Human Development Index (HDI) prediction
project. Loads the pre-trained Linear Regression model and Country label
encoder, serves the home page and prediction page, and handles the
/predict POST route.
"""

from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model", "hdi_model.pkl")
ENCODER_PATH = os.path.join(BASE_DIR, "model", "country_encoder.pkl")

# Load trained model and country encoder
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(ENCODER_PATH, "rb") as f:
    country_encoder = pickle.load(f)

COUNTRIES = sorted(list(country_encoder.classes_))


def classify_hdi(score):
    """Map a numeric HDI score to its official UNDP development tier."""
    if score >= 0.800:
        return "Very High"
    elif score >= 0.700:
        return "High"
    elif score >= 0.550:
        return "Medium"
    else:
        return "Low"


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/predict-page")
def predict_page():
    return render_template("indexnew.html", countries=COUNTRIES)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        country = request.form.get("country")
        life_expectancy = float(request.form.get("life_expectancy"))
        mean_schooling = float(request.form.get("mean_schooling"))
        gni = float(request.form.get("gni"))
        internet_users = float(request.form.get("internet_users"))

        # Encode country; fall back to 0 if unseen
        if country in country_encoder.classes_:
            country_encoded = country_encoder.transform([country])[0]
        else:
            country_encoded = 0

        features = pd.DataFrame(
            [[country_encoded, life_expectancy, mean_schooling, gni, internet_users]],
            columns=["Country_Encoded", "Life_Expectancy", "Mean_Years_Schooling",
                     "GNI_per_capita", "Internet_Users_Percent"],
        )

        prediction = model.predict(features)[0]
        prediction = float(np.clip(prediction, 0, 1))
        category = classify_hdi(prediction)

        result_text = f"{category} HDI  {round(prediction, 2)}"

        return render_template(
            "indexnew.html",
            countries=COUNTRIES,
            prediction_text=result_text,
            selected_country=country,
        )
    except Exception as e:
        return render_template(
            "indexnew.html",
            countries=COUNTRIES,
            prediction_text=f"Error: could not generate prediction ({e})",
        )


if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
