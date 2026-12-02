"""Data cleaning and preprocessing pipeline for student performance data."""

from dataclasses import dataclass
from pathlib import Path
import numpy as np
import pandas as pd


SCORE_COLUMNS = [
    "math_score",
    "programming_score",
    "statistics_score",
    "communication_score",
]


@dataclass
class CleaningReport:
    """Summary metrics recorded during data cleaning."""

    raw_rows: int
    duplicates_removed: int
    out_of_range_fixed: int
    missing_values_imputed: int
    cleaned_rows: int


def _normalize_gender(value: object) -> str:
    if pd.isna(value):
        return "Unknown"
    text = str(value).strip().lower()
    if text in {"m", "male"}:
        return "Male"
    if text in {"f", "female"}:
        return "Female"
    return text.title()


def _assign_grade(avg_score: float) -> str:
    if avg_score >= 90:
        return "A+"
    if avg_score >= 80:
        return "A"
    if avg_score >= 70:
        return "B"
    if avg_score >= 60:
        return "C"
    if avg_score >= 50:
        return "D"
    return "F"


def _assign_attendance_band(attendance_pct: float) -> str:
    if attendance_pct >= 90:
        return "Excellent (90-100%)"
    if attendance_pct >= 75:
        return "Good (75-89%)"
    if attendance_pct >= 60:
        return "Average (60-74%)"
    return "At-Risk (<60%)"


def clean_student_data(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, CleaningReport]:
    """Clean, validate, impute, and enrich the raw student performance dataset."""
    df = raw_df.copy()
    raw_rows = len(df)

    # 1. Remove exact duplicates and duplicate student_ids
    df = df.drop_duplicates()
    df = df.drop_duplicates(subset=["student_id"], keep="first").reset_index(drop=True)
    duplicates_removed = raw_rows - len(df)

    # 2. Standardize string columns
    df["gender"] = df["gender"].apply(_normalize_gender)
    for col in ["department", "extracurricular", "parental_support"]:
        df[col] = df[col].astype(str).str.strip().str.title()
        # Preserve exact "Computer Science" / "Data Science" casing (already title-cased)

    # 3. Fix out-of-range numeric values by setting invalid entries to NaN before imputation
    out_of_range_fixed = 0
    bounded_cols = ["attendance_pct", *SCORE_COLUMNS]
    for col in bounded_cols:
        invalid_mask = (df[col] < 0) | (df[col] > 100)
        count_invalid = int(invalid_mask.sum())
        if count_invalid > 0:
            out_of_range_fixed += count_invalid
            df.loc[invalid_mask, col] = np.nan

    # 4. Impute missing numeric values using department median (fallback to global median)
    numeric_cols = ["study_hours_per_week", "attendance_pct", *SCORE_COLUMNS]
    missing_values_imputed = int(df[numeric_cols].isna().sum().sum())
    for col in numeric_cols:
        dept_medians = df.groupby("department")[col].transform("median")
        df[col] = df[col].fillna(dept_medians).fillna(df[col].median()).round(1)

    # 5. Feature engineering
    df["average_score"] = df[SCORE_COLUMNS].mean(axis=1).round(2)
    df["total_score"] = df[SCORE_COLUMNS].sum(axis=1).round(1)
    df["grade"] = df["average_score"].apply(_assign_grade)
    df["attendance_band"] = df["attendance_pct"].apply(_assign_attendance_band)
    df["pass_status"] = np.where(df["average_score"] >= 50.0, "Pass", "Fail")

    report = CleaningReport(
        raw_rows=raw_rows,
        duplicates_removed=duplicates_removed,
        out_of_range_fixed=out_of_range_fixed,
        missing_values_imputed=missing_values_imputed,
        cleaned_rows=len(df),
    )
    return df, report


def run_cleaning_pipeline(raw_path: Path, processed_path: Path) -> tuple[pd.DataFrame, CleaningReport]:
    """Load raw CSV, clean data, and export cleaned CSV + Excel workbook."""
    raw_df = pd.read_csv(raw_path)
    cleaned_df, report = clean_student_data(raw_df)

    processed_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(processed_path, index=False)

    excel_path = processed_path.with_suffix(".xlsx")
    cleaned_df.to_excel(excel_path, index=False, sheet_name="Cleaned_Student_Data")
    return cleaned_df, report


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    df_clean, summary = run_cleaning_pipeline(
        root / "data" / "raw" / "student_performance_raw.csv",
        root / "data" / "processed" / "student_performance_cleaned.csv",
    )
    print(summary)
