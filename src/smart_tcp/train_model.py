"""Train model for Smart TCP (placeholder)."""
from __future__ import annotations
import argparse, joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from .data_preparation import prepare_dataframe

def train(input_csv: str, model_out: str = "model.pkl") -> None:
    df = pd.read_csv(input_csv)
    df = prepare_dataframe(df)
    # Placeholder: naive synthetic targets if none
    y = df[df.columns[-1]] if df.shape[1] > 1 else pd.Series(range(len(df)))
    X = df.drop(columns=[y.name]) if y.name in df.columns else df
    model = RandomForestRegressor(n_estimators=10, random_state=42)
    model.fit(X, y)
    joblib.dump(model, model_out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True, help="Path to training CSV")
    ap.add_argument("--out", default="model.pkl", help="Output model path")
    args = ap.parse_args()
    train(args.input, args.out)