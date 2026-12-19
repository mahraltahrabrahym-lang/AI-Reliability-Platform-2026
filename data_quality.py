
import pandas as pd


def analyze_data_quality(data):

    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input must be a DataFrame")

    if data.empty:
        raise ValueError("Dataset is empty")

    missing_values = data.isnull().sum()

    duplicate_rows = data.duplicated().sum()

    total_cells = data.size

    missing_count = int(missing_values.sum())

    missing_percentage = (
        round(missing_count / total_cells * 100, 2)
        if total_cells > 0 else 0
    )

    results = {
        "Total Rows": len(data),
        "Total Columns": len(data.columns),
        "Missing Values": missing_count,
        "Missing Percentage": missing_percentage,
        "Duplicate Rows": int(duplicate_rows),
        "Data Types": {
            column: str(dtype)
            for column, dtype in data.dtypes.items()
        },
        "Quality Status": (
            "Good"
            if missing_count == 0 and duplicate_rows == 0
            else "Needs Review"
        )
    }

    return results
