from pathlib import Path
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "student_performance_model.joblib"

def main():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Run train.py first to create the model.")
    model = joblib.load(MODEL_PATH)
    sample = pd.DataFrame([{
        "study_hours": 5,
        "attendance": 80,
        "previous_score": 65,
        "study_attendance_interaction": 4.0,
    }])
    prediction = model.predict(sample)[0]
    print(f"Predicted final score: {prediction:.2f}")

if __name__ == "__main__":
    main()
