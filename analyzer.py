
import pandas as pd
import numpy as np


def validate_data(df):
    errors = []

    if df.empty:
        errors.append("The uploaded CSV is empty.")

    if df.columns.duplicated().any():
        errors.append("Duplicate column names detected.")

    if df.isnull().all().any():
        errors.append("Some columns contain only missing values.")

    return errors


def get_summary(df):
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numeric_summary": df.describe().round(2)
    }


def detect_anomalies(df):
    numeric = df.select_dtypes(include=np.number)

    if numeric.empty:
        return pd.DataFrame()

    anomalies = pd.DataFrame(index=df.index)

    for col in numeric.columns:
        std = numeric[col].std()

        if pd.isna(std) or std == 0:
            continue

        z_score = (numeric[col] - numeric[col].mean()) / std
        anomalies[col] = z_score.abs() > 2

    flagged = anomalies.any(axis=1)

    return df.loc[flagged].copy()


def get_top_category(df, category, metric):
    result = (
        df.groupby(category)[metric]
        .sum()
        .sort_values(ascending=False)
    )

    return result


def monthly_trend(df, date_col, metric):
    data = df.copy()

    data[date_col] = pd.to_datetime(
        data[date_col], errors="coerce"
    )

    data = data.dropna(subset=[date_col])

    return (
        data.groupby(data[date_col].dt.to_period("M"))[metric]
        .sum()
        .reset_index()
    )
