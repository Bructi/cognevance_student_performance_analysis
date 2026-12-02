"""Generate an executable Jupyter notebook for Level 1 Student Performance Analysis."""

from pathlib import Path
import nbformat as nbf


def build_notebook(notebook_path: Path) -> None:
    """Create a clean, structured Jupyter notebook covering all Level 1 tasks."""
    nb = nbf.v4.new_notebook()
    cells = [
        nbf.v4.new_markdown_cell(
            "# Level 1: Student Performance Analysis\n"
            "**Cognevance Technologies — Data Science & Data Analytics**  \n"
            "**Author:** Aniket Dhoke\n\n"
            "This notebook walks through:\n"
            "1. Loading the raw student academic performance dataset\n"
            "2. Data cleaning & preprocessing (deduplication, normalization, range validation, imputation)\n"
            "3. Exploratory data analysis (marks, attendance, department & semester trends)\n"
            "4. Visualizations (bar graphs, histograms, pie charts, scatter & regression, correlation heatmap)\n"
            "5. Attendance vs. academic score relationship analysis\n"
            "6. Key insights, learnings, and acknowledgements"
        ),
        nbf.v4.new_code_cell(
            "import sys\n"
            "from pathlib import Path\n\n"
            "PROJECT_ROOT = Path.cwd().parent if Path.cwd().name == 'notebooks' else Path.cwd()\n"
            "if str(PROJECT_ROOT) not in sys.path:\n"
            "    sys.path.insert(0, str(PROJECT_ROOT))\n\n"
            "import pandas as pd\n"
            "from src.data_cleaning import run_cleaning_pipeline\n"
            "from src.analysis import analyze_student_performance\n"
            "from src.visualizations import generate_all_charts"
        ),
        nbf.v4.new_markdown_cell("## 1. Load & Inspect Raw Data"),
        nbf.v4.new_code_cell(
            "raw_path = PROJECT_ROOT / 'data' / 'raw' / 'student_performance_raw.csv'\n"
            "raw_df = pd.read_csv(raw_path)\n"
            "print(f'Raw shape: {raw_df.shape}')\n"
            "raw_df.head()"
        ),
        nbf.v4.new_markdown_cell("## 2. Clean & Preprocess Data"),
        nbf.v4.new_code_cell(
            "processed_path = PROJECT_ROOT / 'data' / 'processed' / 'student_performance_cleaned.csv'\n"
            "cleaned_df, report = run_cleaning_pipeline(raw_path, processed_path)\n"
            "print(report)\n"
            "cleaned_df.head()"
        ),
        nbf.v4.new_markdown_cell("## 3. Exploratory Data Analysis & Trends"),
        nbf.v4.new_code_cell(
            "results = analyze_student_performance(cleaned_df)\n"
            "print('Overall Metrics:', results['overall'])\n"
            "print('\\nDepartment Summary:')\n"
            "display(results['departments'])\n"
            "print('\\nAttendance Band Summary:')\n"
            "display(results['attendance_bands'])"
        ),
        nbf.v4.new_markdown_cell("## 4. Attendance vs. Academic Score Relationship"),
        nbf.v4.new_code_cell(
            "for k, v in results['correlations'].items():\n"
            "    print(f'{k}: {v}')"
        ),
        nbf.v4.new_markdown_cell("## 5. Generate Visualizations"),
        nbf.v4.new_code_cell(
            "charts = generate_all_charts(cleaned_df, PROJECT_ROOT / 'outputs' / 'charts')\n"
            "print(f'Generated {len(charts)} charts in outputs/charts/')"
        ),
        nbf.v4.new_markdown_cell(
            "## 6. Key Learnings & Gratitude\n\n"
            "- **Data Hygiene First:** Removing duplicates, normalizing categorical labels, and fixing out-of-range anomalies before analysis prevented subtle distortion in summary metrics.\n"
            "- **Statistical Storytelling:** Combining Pearson/Spearman correlations and linear regression with visual charts clearly demonstrated how attendance drives academic performance.\n\n"
            "Thank you to **Cognevance Technologies** for designing this hands-on Level 1 project.\n\n"
            "*— Aniket Dhoke*"
        ),
    ]
    nb["cells"] = cells
    notebook_path.parent.mkdir(parents=True, exist_ok=True)
    with notebook_path.open("w", encoding="utf-8") as f:
        nbf.write(nb, f)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    out = root / "notebooks" / "student_performance_analysis.ipynb"
    build_notebook(out)
    print(f"Created notebook: {out}")
