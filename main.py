"""End-to-end runner for Level 1: Student Performance Analysis."""

import json
from pathlib import Path

from src.analysis import analyze_student_performance, export_analysis_summary
from src.data_cleaning import run_cleaning_pipeline
from src.excel_report import build_excel_dashboard
from src.generate_dataset import generate_raw_dataset
from src.html_report import build_html_dashboard
from src.visualizations import generate_all_charts


def main() -> None:
    """Execute dataset generation, cleaning, analysis, and visualization."""
    root = Path(__file__).resolve().parent
    raw_path = root / "data" / "raw" / "student_performance_raw.csv"
    processed_path = root / "data" / "processed" / "student_performance_cleaned.csv"
    charts_dir = root / "outputs" / "charts"
    summary_dir = root / "outputs" / "summaries"

    if not raw_path.exists():
        generate_raw_dataset(raw_path)

    cleaned_df, cleaning_report = run_cleaning_pipeline(raw_path, processed_path)
    analysis_results = analyze_student_performance(cleaned_df)
    export_analysis_summary(analysis_results, summary_dir)
    chart_paths = generate_all_charts(cleaned_df, charts_dir)
    excel_dashboard = build_excel_dashboard(
        cleaned_df,
        analysis_results,
        root / "outputs" / "Student_Performance_Dashboard.xlsx",
    )
    html_dashboard = build_html_dashboard(
        analysis_results,
        chart_paths,
        root / "reports" / "student_performance_dashboard.html",
    )

    metrics_payload = {
        "cleaning": cleaning_report.__dict__,
        "overall": analysis_results["overall"],
        "subjects": analysis_results["subjects"],
        "grade_distribution": analysis_results["grade_distribution"],
        "correlations": analysis_results["correlations"],
        "charts_generated": [p.name for p in chart_paths],
    }
    summary_dir.mkdir(parents=True, exist_ok=True)
    (summary_dir / "metrics.json").write_text(json.dumps(metrics_payload, indent=2), encoding="utf-8")

    print("Pipeline completed successfully.")
    print(f"Cleaned rows: {cleaning_report.cleaned_rows} (removed {cleaning_report.duplicates_removed} duplicates)")
    print(f"Attendance vs Score Pearson r: {analysis_results['correlations']['attendance_vs_score_pearson_r']}")
    print(f"Charts generated: {len(chart_paths)}")
    print(f"Excel dashboard: {excel_dashboard}")
    print(f"HTML dashboard: {html_dashboard}")


if __name__ == "__main__":
    main()
