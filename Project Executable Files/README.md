# Human Development Index (HDI) Prediction — Flask ML Web App

A machine learning web application that predicts a country's **Human
Development Index (HDI)** score and classifies it into one of four UNDP
development tiers — **Very High, High, Medium, Low** — based on life
expectancy, education, income (GNI per capita), and internet-access
indicators.

---

## Project Structure

```
HDI_Project/
├── app.py                     # Flask application (routes + prediction logic)
├── requirements.txt
├── README.md
├── data/
│   ├── generate_dataset.py    # Builds the training dataset
│   └── HDI_Dataset.csv        # 101-country dataset used for training
├── model/
│   ├── train_model.py         # EDA + preprocessing + training + evaluation
│   ├── hdi_model.pkl          # Trained Linear Regression model (pickled)
│   └── country_encoder.pkl    # LabelEncoder for the Country feature
├── static/
│   ├── css/style.css          # App styling (dark theme, glass card UI)
│   └── images/                # Saved EDA plots (heatmap, strip plots)
└── templates/
    ├── home.html               # Landing / intro page
    └── indexnew.html           # Prediction form + result page
```

## Epics Covered

1. **Environment Setup** – `requirements.txt`, folder structure.
2. **Library Imports** – NumPy, Pandas, Matplotlib, Seaborn, scikit-learn,
   Pickle, Flask.
3. **Dataset** – `data/generate_dataset.py` builds a 101-country dataset
   with realistic Life Expectancy, Mean Years of Schooling, Expected Years
   of Schooling, GNI per capita, and Internet Users (%), then computes the
   HDI score using the **official UNDP formula** and buckets it into
   Very High / High / Medium / Low tiers.
4. **Preprocessing** – Label-encodes `Country`, fills missing values with
   the column mean (`X.fillna(X.mean())`).
5. **Train/Test Split** – `train_test_split(X, Y, test_size=0.2)`.
6. **Model Fitting** – `sklearn.linear_model.LinearRegression`, achieving
   **R² ≈ 0.96** on the held-out test set.
7. **Model Saving** – Model and label encoder serialized with `pickle`
   into `model/hdi_model.pkl` and `model/country_encoder.pkl`.
8. **Flask Web App** – `app.py` loads the pickled model, serves the home
   page and prediction form, and returns a rounded HDI score + tier label
   on submit.

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Regenerate the dataset and retrain the model
cd data && python generate_dataset.py && cd ..
cd model && python train_model.py && cd ..

# 3. Launch the Flask app
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

- `/` — Home page with a project introduction.
- `/predict-page` — Prediction form (select country, enter indicators).
- `/predict` — POST route handling form submission and returning the
  predicted HDI score + development tier.

## Model Inputs

| Field | Range |
|---|---|
| Country | dropdown (101 countries) |
| Life expectancy | 50 – 89 years |
| Mean years of schooling | 1 – 17 years |
| GNI per capita (PPP $) | 740 – 149,000 |
| Internet users | 0 – 100 % |

## HDI Classification Thresholds (UNDP)

| Tier | HDI Score |
|---|---|
| Very High | ≥ 0.800 |
| High | 0.700 – 0.799 |
| Medium | 0.550 – 0.699 |
| Low | < 0.550 |

## Notes

- The dataset in this repo is **synthetically generated** (not scraped
  from Kaggle/UNDP directly) but follows the real UNDP HDI computation
  formula, so relationships between features and the target are realistic
  and the model generalizes sensibly. Swap in a real UNDP/Kaggle CSV with
  the same column names to retrain on authentic data if needed.
- This is an educational project — predictions are estimates, not
  official HDI figures.
