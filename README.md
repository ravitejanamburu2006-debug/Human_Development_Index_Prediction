# Human Development Index (HDI) Prediction

AI/ML internship project repository, following the SmartBridge / SmartInternz
8-phase deliverable structure.

## ⚠️ Before you push — 2 things to personalize

1. **Team ID & member names**: open `generate_docs.py` and set `TEAM_ID` and
   `TEAM_MEMBERS` at the top, then re-run `python3 generate_docs.py` to
   regenerate all 22 PDFs with your real details (currently placeholders).
2. **Real dataset**: `Project Executable Files/data/` currently contains
   **synthetic** data generated from the official UNDP HDI formula, so the
   whole pipeline runs out-of-the-box. Swap in a real UNDP or Kaggle
   "Human Development Index" dataset before final submission and re-run
   `train_model.py` — see the README inside that folder for details.

## Repository Structure

```
├── 1. Brainstorming & Ideation/        (3 filled PDFs)
├── 2. Requirement Analysis/            (4 filled PDFs)
├── 3. Project Design Phase/            (3 filled PDFs)
├── 4. Project Planning Phase/          (1 filled PDF)
├── 5. Project Development Phase/       (3 filled PDFs)
├── 6.Project Testing/                  (1 filled PDF)
├── 7.Project Documentation/            (2 filled PDFs)
├── 8.Project Demonstration/            (5 filled PDFs)
├── Project Executable Files/           <- ALL THE ACTUAL CODE
│   ├── data/                           synthetic dataset + generator script
│   ├── model/                          train_model.py + trained .pkl artifacts
│   ├── templates/                      home.html, indexnew.html
│   ├── static/                         style.css, EDA images
│   ├── app.py                          Flask web app
│   ├── requirements.txt
│   └── README.md                       detailed run instructions
├── assets/                             diagrams + screenshots used in the PDFs
├── doc_builder.py                      shared PDF-building helper
├── generate_docs.py                    regenerates all 22 PDFs (edit team info here)
├── make_diagrams.py                    regenerates the ER / architecture / DFD images
└── README.md                           this file
```

## Quick start (run the actual project)

```
cd "Project Executable Files"
pip install -r requirements.txt
python app.py              # http://127.0.0.1:5000/
```

## Push to GitHub

```
git init
git add .
git commit -m "Human Development Index Prediction - full deliverables + code"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

`hdi_model.pkl` is only a few KB, well under GitHub's file size limits, so
it's safe to commit directly.
