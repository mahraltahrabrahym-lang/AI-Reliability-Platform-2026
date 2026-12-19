
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report
)


def evaluate_model(data):

    required_columns = ["actual", "predicted"]

    for column in required_columns:
        if column not in data.columns:
            raise ValueError(
                f"Missing column: {column}"
            )

    actual = data["actual"]
    predicted = data["predicted"]

    if len(data) == 0:
        raise ValueError("Dataset is empty")

    if actual.isna().any() or predicted.isna().any():
        raise ValueError("Missing values detected")

    results = {
        "Accuracy": accuracy_score(
            actual, predicted
        ),
        "Precision": precision_score(
            actual, predicted,
            average="weighted",
            zero_division=0
        ),
        "Recall": recall_score(
            actual, predicted,
            average="weighted",
            zero_division=0
        ),
        "F1 Score": f1_score(
            actual, predicted,
            average="weighted",
            zero_division=0
        )
    }

    report = classification_report(
        actual,
        predicted,
        zero_division=0
    )

    return results, report
