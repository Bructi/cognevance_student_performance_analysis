"""Statistical and exploratory analysis for student academic performance."""

from pathlib import Path
from typing import Any
import pandas as pd
from scipy import stats

from src.data_cleaning import SCORE_COLUMNS


def analyze_student_performance(df: pd.DataFrame) -> dict[str, Any]:
    """Compute descriptive statistics, trends, and attendance-score relationships."""
    overall_stats = {
        "total_students": len(df),
        "mean_average_score": round(float(df["average_score"].mean()), 2),
        "median_average_score": round(float(df["average_score"].median()), 2),
        "std_average_score": round(float(df["average_score"].std()), 2),
        "min_average_score": round(float(df["average_score"].min()), 2),
        "max_average_score": round(float(df["average_score"].max()), 2),
        "mean_attendance_pct": round(float(df["attendance_pct"].mean()), 2),
        "mean_study_hours": round(float(df["study_hours_per_week"].mean()), 2),
        "pass_rate_pct": round(float((df["pass_status"] == "Pass").mean() * 100), 2),
    }

    subject_summary = (
        df[SCORE_COLUMNS]
        .agg(["mean", "median", "std", "min", "max"])
        .round(2)
        .to_dict()
    )

    department_summary = (
        df.groupby("department", as_index=False)
        .agg(
            student_count=("student_id", "count"),
            avg_score=("average_score", "mean"),
            avg_attendance=("attendance_pct", "mean"),
            avg_study_hours=("study_hours_per_week", "mean"),
            pass_rate=("pass_status", lambda s: (s == "Pass").mean() * 100),
        )
        .round(2)
        .sort_values("avg_score", ascending=False)
    )

    attendance_band_summary = (
        df.groupby("attendance_band", as_index=False)
        .agg(
            student_count=("student_id", "count"),
            avg_score=("average_score", "mean"),
            median_score=("average_score", "median"),
            pass_rate=("pass_status", lambda s: (s == "Pass").mean() * 100),
        )
        .round(2)
        .sort_values("avg_score", ascending=False)
    )

    semester_trend = (
        df.groupby("semester", as_index=False)
        .agg(
            student_count=("student_id", "count"),
            avg_score=("average_score", "mean"),
            avg_attendance=("attendance_pct", "mean"),
        )
        .round(2)
        .sort_values("semester")
    )

    grade_distribution = (
        df["grade"]
        .value_counts()
        .reindex(["A+", "A", "B", "C", "D", "F"], fill_value=0)
        .to_dict()
    )

    # Correlation & linear regression: Attendance vs Average Score
    pearson_res: Any = stats.pearsonr(df["attendance_pct"], df["average_score"])
    spearman_res: Any = stats.spearmanr(df["attendance_pct"], df["average_score"])
    linreg: Any = stats.linregress(df["attendance_pct"], df["average_score"])

    # Study hours vs Average Score
    study_res: Any = stats.pearsonr(df["study_hours_per_week"], df["average_score"])

    parental_support_summary = (
        df.groupby("parental_support", as_index=False)
        .agg(
            student_count=("student_id", "count"),
            avg_score=("average_score", "mean"),
            avg_study_hours=("study_hours_per_week", "mean"),
            pass_rate=("pass_status", lambda s: (s == "Pass").mean() * 100),
        )
        .round(2)
        .sort_values(by="avg_score", ascending=False)
    )

    extracurricular_summary = (
        df.groupby("extracurricular", as_index=False)
        .agg(
            student_count=("student_id", "count"),
            avg_score=("average_score", "mean"),
            avg_communication=("communication_score", "mean"),
            pass_rate=("pass_status", lambda s: (s == "Pass").mean() * 100),
        )
        .round(2)
        .sort_values(by="avg_score", ascending=False)
    )

    correlations = {
        "attendance_vs_score_pearson_r": round(float(pearson_res[0]), 4),
        "attendance_vs_score_pearson_p": float(pearson_res[1]),
        "attendance_vs_score_spearman_r": round(float(spearman_res[0]), 4),
        "attendance_vs_score_spearman_p": float(spearman_res[1]),
        "attendance_regression_slope": round(float(linreg.slope), 4),
        "attendance_regression_intercept": round(float(linreg.intercept), 4),
        "attendance_r_squared": round(float(linreg.rvalue ** 2), 4),
        "study_hours_vs_score_pearson_r": round(float(study_res[0]), 4),
        "study_hours_vs_score_pearson_p": float(study_res[1]),
    }

    return {
        "overall": overall_stats,
        "subjects": subject_summary,
        "departments": department_summary,
        "attendance_bands": attendance_band_summary,
        "semester_trend": semester_trend,
        "parental_support": parental_support_summary,
        "extracurricular": extracurricular_summary,
        "grade_distribution": grade_distribution,
        "correlations": correlations,
    }


def export_analysis_summary(results: dict[str, Any], output_dir: Path) -> None:
    """Save tabular summaries as CSV files for reproducibility."""
    output_dir.mkdir(parents=True, exist_ok=True)
    results["departments"].to_csv(output_dir / "department_summary.csv", index=False)
    results["attendance_bands"].to_csv(output_dir / "attendance_band_summary.csv", index=False)
    results["semester_trend"].to_csv(output_dir / "semester_trend.csv", index=False)
    results["parental_support"].to_csv(output_dir / "parental_support_summary.csv", index=False)
    results["extracurricular"].to_csv(output_dir / "extracurricular_summary.csv", index=False)
