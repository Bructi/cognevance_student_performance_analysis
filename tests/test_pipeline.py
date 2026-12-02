"""Unit and integration tests for the Student Performance Analysis pipeline."""

from pathlib import Path
import pandas as pd

from src.analysis import analyze_student_performance
from src.data_cleaning import SCORE_COLUMNS, clean_student_data, run_cleaning_pipeline
from src.excel_report import build_excel_dashboard
from src.generate_dataset import generate_raw_dataset
from src.html_report import build_html_dashboard
from src.visualizations import generate_all_charts


def test_generate_and_clean_dataset(tmp_path: Path) -> None:
    raw_path = tmp_path / "raw.csv"
    processed_path = tmp_path / "cleaned.csv"

    raw_df = generate_raw_dataset(raw_path, n_students=120, seed=7)
    assert len(raw_df) == 132  # 120 + 12 duplicates

    cleaned_df, report = run_cleaning_pipeline(raw_path, processed_path)
    assert report.cleaned_rows == 120
    assert report.duplicates_removed == 12
    assert report.out_of_range_fixed >= 4
    assert report.missing_values_imputed > 0
    assert processed_path.exists()
    assert processed_path.with_suffix(".xlsx").exists()

    # No missing values remain
    assert cleaned_df.isna().sum().sum() == 0
    # Standardized gender values
    assert set(cleaned_df["gender"].unique()).issubset({"Male", "Female"})
    # Bounded scores & attendance
    assert (cleaned_df["attendance_pct"].between(0, 100)).all()
    for col in SCORE_COLUMNS:
        assert (cleaned_df[col].between(0, 100)).all()


def test_analysis_and_visualizations(tmp_path: Path) -> None:
    raw_df = generate_raw_dataset(tmp_path / "raw.csv", n_students=150, seed=42)
    cleaned_df, _ = clean_student_data(raw_df)

    results = analyze_student_performance(cleaned_df)
    assert results["overall"]["total_students"] == 150
    assert results["correlations"]["attendance_vs_score_pearson_r"] > 0.3
    assert results["correlations"]["attendance_vs_score_pearson_p"] < 0.05

    charts = generate_all_charts(cleaned_df, tmp_path / "charts")
    assert len(charts) == 8
    for chart_path in charts:
        assert chart_path.exists()
        assert chart_path.stat().st_size > 5_000

    excel_path = build_excel_dashboard(cleaned_df, results, tmp_path / "dashboard.xlsx")
    assert excel_path.exists()
    assert excel_path.stat().st_size > 5_000

    html_path = build_html_dashboard(results, charts, tmp_path / "dashboard.html")
    assert html_path.exists()
    assert "Aniket Dhoke" in html_path.read_text(encoding="utf-8")
