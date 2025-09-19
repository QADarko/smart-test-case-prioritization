"""Prioritize tests using a trained model (placeholder)."""
from __future__ import annotations
import argparse, joblib, pandas as pd
from .data_preparation import prepare_dataframe

def prioritize_tests(input_csv: str, model_path: str, out_csv: str = "prioritized_tests.csv") -> None:
    model = joblib.load(model_path)
    df = pd.read_csv(input_csv)
    X = prepare_dataframe(df).select_dtypes(include="number")
    if X.empty:
        X = pd.DataFrame({"idx": range(len(df))})
    scores = model.predict(X)
    result = df.copy()
    result["priority_score"] = scores
    result = result.sort_values("priority_score", ascending=False)
    result.to_csv(out_csv, index=False)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Path to test features CSV")
    ap.add_argument("--model", required=True, help="Path to trained model.pkl")
    ap.add_argument("--out", default="prioritized_tests.csv", help="Output CSV")
    args = ap.parse_args()
    prioritize_tests(args.input, args.model, args.out)