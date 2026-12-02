"""Generate a formatted multi-sheet Excel dashboard workbook."""

from pathlib import Path
from typing import Any
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils.dataframe import dataframe_to_rows


HEADER_FILL = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=11)
TITLE_FONT = Font(color="1F4E78", bold=True, size=14)


def _write_dataframe_sheet(wb: Workbook, title: str, df: pd.DataFrame) -> Any:
    ws = wb.create_sheet(title=title)
    for r_idx, row in enumerate(dataframe_to_rows(df, index=False, header=True), start=1):
        ws.append(row)
        if r_idx == 1:
            for cell in ws[r_idx]:
                cell.fill = HEADER_FILL
                cell.font = HEADER_FONT
                cell.alignment = Alignment(horizontal="center", vertical="center")

    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max(max_len + 4, 12)
    return ws


def build_excel_dashboard(
    cleaned_df: pd.DataFrame,
    analysis_results: dict[str, Any],
    output_path: Path,
) -> Path:
    """Create a multi-sheet Excel workbook with KPIs, summaries, charts, and cleaned data."""
    wb = Workbook()
    ws_kpi = wb.active
    assert ws_kpi is not None
    ws_kpi.title = "Executive_KPIs"

    ws_kpi["A1"] = "Student Performance Analysis — Executive Summary (Aniket Dhoke)"
    ws_kpi["A1"].font = TITLE_FONT

    overall = analysis_results["overall"]
    corr = analysis_results["correlations"]
    kpi_rows = [
        ("Metric", "Value"),
        ("Total Unique Students", overall["total_students"]),
        ("Mean Average Score", overall["mean_average_score"]),
        ("Median Average Score", overall["median_average_score"]),
        ("Mean Attendance (%)", overall["mean_attendance_pct"]),
        ("Mean Study Hours / Week", overall["mean_study_hours"]),
        ("Pass Rate (%)", overall["pass_rate_pct"]),
        ("Attendance vs Score (Pearson r)", corr["attendance_vs_score_pearson_r"]),
        ("Attendance vs Score (R-squared)", corr["attendance_r_squared"]),
        ("Study Hours vs Score (Pearson r)", corr["study_hours_vs_score_pearson_r"]),
    ]
    for idx, (k, v) in enumerate(kpi_rows, start=3):
        ws_kpi[f"A{idx}"] = k
        ws_kpi[f"B{idx}"] = v
        if idx == 3:
            ws_kpi[f"A{idx}"].fill = HEADER_FILL
            ws_kpi[f"B{idx}"].fill = HEADER_FILL
            ws_kpi[f"A{idx}"].font = HEADER_FONT
            ws_kpi[f"B{idx}"].font = HEADER_FONT

    ws_kpi.column_dimensions["A"].width = 36
    ws_kpi.column_dimensions["B"].width = 18

    ws_dept = _write_dataframe_sheet(wb, "Department_Summary", analysis_results["departments"])
    chart_dept = BarChart()
    chart_dept.title = "Average Score by Department"
    chart_dept.y_axis.title = "Average Score"
    chart_dept.x_axis.title = "Department"
    data_ref = Reference(ws_dept, min_col=3, min_row=1, max_row=len(analysis_results["departments"]) + 1)
    cats_ref = Reference(ws_dept, min_col=1, min_row=2, max_row=len(analysis_results["departments"]) + 1)
    chart_dept.add_data(data_ref, titles_from_data=True)
    chart_dept.set_categories(cats_ref)
    chart_dept.legend = None
    ws_dept.add_chart(chart_dept, "H2")

    _write_dataframe_sheet(wb, "Attendance_Bands", analysis_results["attendance_bands"])
    _write_dataframe_sheet(wb, "Semester_Trend", analysis_results["semester_trend"])
    _write_dataframe_sheet(wb, "Parental_Support", analysis_results["parental_support"])
    _write_dataframe_sheet(wb, "Extracurricular", analysis_results["extracurricular"])
    _write_dataframe_sheet(wb, "Cleaned_Data", cleaned_df)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    wb.save(output_path)
    return output_path
