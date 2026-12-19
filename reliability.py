
import pandas as pd


def check_prediction_reliability(data):

    if data.empty:
        raise ValueError("Dataset is empty")

    if data.isnull().any().any():
        raise ValueError("Missing values detected")

    if len(data.columns) < 2:
        raise ValueError(
            "At least two prediction columns are required"
        )

    predictions = data

    row_agreement = (
        predictions.nunique(axis=1) == 1
    )

    agreement_rate = row_agreement.mean()

    results = {
        "Total Samples": len(data),
        "Prediction Runs": len(data.columns),
        "Agreement Rate": round(
            agreement_rate * 100, 2
        ),
        "Consistency": (
            "High" if agreement_rate >= 0.90
            else "Medium" if agreement_rate >= 0.70
            else "Low"
        )
    }

    return results
