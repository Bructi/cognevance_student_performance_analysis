# Cognevance Technologies — Level 1: Student Performance Analysis

**Project Title:** Student Performance Analysis  
**Level:** Level 1 (Easy)  
**Domain:** Data Science & Data Analytics  
**Author:** Aniket Dhoke  

This project was built as part of the **Cognevance Technologies** Data Science & Data Analytics program. It takes a raw, imperfect student academic dataset through a complete, reproducible analytics workflow—from cleaning messy records and validating data quality to uncovering how attendance and study habits shape academic performance.

---

## Project Structure

```text
cognevance_student_performance_analysis/
├── data/
│   ├── raw/
│   │   └── student_performance_raw.csv          # Raw dataset (512 rows with intentional anomalies)
│   └── processed/
│       ├── student_performance_cleaned.csv      # Cleaned & enriched dataset (500 rows)
│       └── student_performance_cleaned.xlsx     # Excel export of cleaned dataset
├── notebooks/
│   └── student_performance_analysis.ipynb       # Interactive Jupyter notebook walkthrough
├── outputs/
│   ├── charts/                                  # 7 publication-ready PNG visualizations
│   └── summaries/                               # Tabular CSV & JSON metric summaries
├── reports/
│   └── project_report.md                        # Comprehensive findings & recommendations report
├── src/
│   ├── generate_dataset.py                      # Reproducible raw dataset generator
│   ├── data_cleaning.py                         # Deduplication, normalization, validation, imputation
│   ├── analysis.py                              # Descriptive stats, groupbys, correlation & regression
│   ├── visualizations.py                        # Bar graphs, histograms, pie charts, scatter & heatmap
│   └── build_notebook.py                        # Notebook generator
├── tests/
│   └── test_pipeline.py                         # Pytest unit & integration tests
├── main.py                                      # End-to-end pipeline runner
└── pyproject.toml                               # Project dependencies & pytest configuration
```

---

## Tools & Libraries Used

- **Python 3.14** (managed with `uv`)
- **Data Processing:** `pandas`, `numpy`, `openpyxl`
- **Statistics:** `scipy` (Pearson & Spearman correlations, linear regression)
- **Visualization:** `matplotlib`, `seaborn`
- **Notebook & Testing:** `nbformat`, `ipykernel`, `pytest`

---

## Workflow

1. **Data Collection / Generation (`src/generate_dataset.py`):** Generates a 500-student dataset with realistic distributions plus intentional duplicates, missing values, inconsistent gender casing, whitespace, and out-of-range anomalies.
2. **Data Cleaning & Preprocessing (`src/data_cleaning.py`):** Removes 12 duplicate rows, normalizes categorical labels, flags and fixes 6 out-of-range values, imputes 81 missing numeric entries using department medians, and engineers `average_score`, `total_score`, `grade`, `attendance_band`, and `pass_status`.
3. **Exploratory & Statistical Analysis (`src/analysis.py`):** Computes overall KPIs, subject/department/semester breakdowns, and attendance-to-score correlation & linear regression.
4. **Visualization (`src/visualizations.py`):** Produces bar graphs, histograms, pie charts, scatter/regression plots, attendance-band boxplots, semester trend lines, and a correlation heatmap.
5. **Reporting (`reports/project_report.md`):** Summarizes findings, statistical evidence, and recommendations.

---

## Quick Start

```bash
# 1. Install dependencies
uv sync

# 2. Run the full analysis pipeline
uv run python main.py

# 3. Run automated tests
uv run pytest -v
```

---

## Final Outcomes

- **Cleaned Dataset:** 500 unique student records with 0 missing values and validated score/attendance bounds (`[0, 100]`).
- **Overall Performance:** Mean score **76.79**, pass rate **99.2%**, mean attendance **81.05%**.
- **Key Finding:** Strong positive correlation between attendance and academic score ($r = 0.5417$, $R^2 = 0.2934$, $p = 1.81 \times 10^{-39}$). Students with 90–100% attendance average **83.90** (100% pass rate) vs. **62.81** (82.35% pass rate) for students below 60% attendance.
- **Deliverables:** Python scripts, `.ipynb` notebook, raw & cleaned CSV/Excel datasets, 8 visualization charts, Excel & HTML dashboards, and full project report.

---

## Visualizations Preview

### Attendance vs. Academic Score
![Attendance vs Academic Score](outputs/charts/05_attendance_vs_score_scatter.png)

### Department & Subject Performance
![Average Score by Department](outputs/charts/01_department_avg_scores.png)
![Subject-Wise Average Scores](outputs/charts/02_subject_avg_scores.png)

### Score & Attendance Distributions
![Score and Attendance Histograms](outputs/charts/03_score_and_attendance_histograms.png)
![Grade and Attendance Pie Charts](outputs/charts/04_grade_and_attendance_pie_charts.png)

### Trends, Correlations & Support Impact
![Attendance Band and Semester Trends](outputs/charts/06_attendance_band_and_semester_trends.png)
![Correlation Heatmap](outputs/charts/07_correlation_heatmap.png)
![Parental Support and Extracurricular Impact](outputs/charts/08_support_and_extracurricular_impact.png)

---

## What I Learned

Working through this Level 1 project reinforced several practical habits that matter in real-world data analytics:
- **Never skip data hygiene:** Even small issues—like 12 duplicate rows, inconsistent gender labels (`M`, `male`, `FEMALE`), or out-of-range scores—quietly skew averages and correlations if not caught early.
- **Group-aware imputation:** Filling missing values using department medians preserves departmental patterns far better than a single global average.
- **Combining stats with visuals:** Pairing Pearson/Spearman correlation and linear regression with scatter plots and attendance-band boxplots makes the "attendance matters" story immediately clear to non-technical stakeholders.
- **Reproducible engineering:** Separating data generation, cleaning, analysis, and visualization into tested Python modules (`pytest`) alongside an interactive Jupyter notebook keeps the project easy to maintain and verify.

---

## Gratitude & Acknowledgements

I am genuinely grateful to **Cognevance Technologies** for designing structured, industry-oriented tasks that bridge raw data handling, statistical thinking, and clear reporting. Thank you to the team and mentors for the opportunity to build and share this work as I continue progressing to Level 2 and Level 3.

*— Aniket Dhoke*
