
import pandas as pd


def analyze_group_fairness(
    data,
    group_column="group",
    actual_column="actual",
    predicted_column="predicted",
    positive_label=1
):

    required = [
        group_column,
        actual_column,
        predicted_column
    ]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"Missing column: {column}"
            )

    if data.empty:
        raise ValueError("Dataset is empty")

    if data[required].isnull().any().any():
        raise ValueError(
            "Missing values detected"
        )

    if data[group_column].nunique() < 2:
        raise ValueError(
            "At least two groups are required"
        )

    group_results = []

    for group_name, group_data in data.groupby(
        group_column
    ):

        actual = group_data[actual_column]
        predicted = group_data[predicted_column]

        positive_actual = actual == positive_label
        negative_actual = actual != positive_label

        positive_prediction = (
            predicted == positive_label
        )

        accuracy = (
            actual == predicted
        ).mean()

        selection_rate = positive_prediction.mean()

        tpr = (
            positive_prediction[positive_actual].mean()
            if positive_actual.any()
            else None
        )

        fpr = (
            positive_prediction[negative_actual].mean()
            if negative_actual.any()
            else None
        )

        group_results.append({
            "Group": str(group_name),
            "Samples": len(group_data),
            "Accuracy": round(float(accuracy), 4),
            "Selection Rate": round(
                float(selection_rate), 4
            ),
            "True Positive Rate": (
                round(float(tpr), 4)
                if tpr is not None else None
            ),
            "False Positive Rate": (
                round(float(fpr), 4)
                if fpr is not None else None
            )
        })

    def calculate_gap(metric):

        values = [
            item[metric]
            for item in group_results
            if item[metric] is not None
        ]

        if len(values) < 2:
            return None

        return round(max(values) - min(values), 4)

    disparities = {
        "Selection Rate Gap": calculate_gap(
            "Selection Rate"
        ),
        "Accuracy Gap": calculate_gap(
            "Accuracy"
        ),
        "TPR Gap": calculate_gap(
            "True Positive Rate"
        ),
        "FPR Gap": calculate_gap(
            "False Positive Rate"
        )
    }

    return {
        "Groups": group_results,
        "Disparities": disparities
    }
