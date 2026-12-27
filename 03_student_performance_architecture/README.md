# Assignment 3 — Student Performance Prediction Project Architecture

## Folder responsibilities
- `data/raw/`: original, unmodified datasets.
- `data/processed/`: cleaned and transformed datasets.
- `notebooks/`: exploratory analysis and experiments.
- `src/`: reusable application and machine-learning source code.
- `models/`: trained model artifacts.
- `reports/`: evaluation results and generated reports.
- `tests/`: automated tests.
- `requirements.txt`: Python dependencies.
- `README.md`: project overview and usage.
- `.gitignore`: files Git should not track.

## Python module responsibilities
- `data_preprocessing.py`: loads raw data, validates columns, handles missing values, and saves cleaned data.
- `feature_engineering.py`: creates model-ready features from cleaned data.
- `train.py`: trains and evaluates a baseline model and saves it.
- `predict.py`: loads the saved model and predicts a student's performance.

## Run
From this folder:
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
pip install -r requirements.txt
python src/data_preprocessing.py
python src/feature_engineering.py
python src/train.py
python src/predict.py
```
The sample pipeline creates a small synthetic dataset if no raw CSV exists, so it can be tested without downloading private/student data.
