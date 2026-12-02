"""Generate a clean, self-contained HTML executive dashboard report."""

from pathlib import Path
from typing import Any


def build_html_dashboard(
    analysis_results: dict[str, Any],
    chart_paths: list[Path],
    output_path: Path,
) -> Path:
    """Render an HTML summary dashboard linking the generated charts and key metrics."""
    overall = analysis_results["overall"]
    corr = analysis_results["correlations"]
    dept_html = analysis_results["departments"].to_html(index=False, classes="data-table")
    band_html = analysis_results["attendance_bands"].to_html(index=False, classes="data-table")

    chart_cards = "\n".join(
        f"""
        <figure class="chart-card">
            <img src="../outputs/charts/{p.name}" alt="{p.stem.replace('_', ' ').title()}">
            <figcaption>{p.stem.replace('_', ' ').title()}</figcaption>
        </figure>
        """
        for p in chart_paths
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Student Performance Analysis — Aniket Dhoke</title>
  <style>
    :root {{
      --bg: #f6f8fb;
      --surface: #ffffff;
      --ink: #1b2638;
      --muted: #5a687c;
      --accent: #1f4e78;
      --border: #dce3ee;
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "Segoe UI", system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--ink);
      line-height: 1.55;
    }}
    header {{
      background: var(--accent);
      color: #fff;
      padding: 2rem 1.5rem;
    }}
    .container {{
      max-width: 1160px;
      margin: 0 auto;
      padding: 1.5rem;
    }}
    header .container {{ padding: 0; }}
    h1 {{ margin: 0 0 0.35rem; font-size: 1.8rem; }}
    .subtitle {{ margin: 0; opacity: 0.9; font-size: 0.98rem; }}
    .kpi-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
      gap: 1rem;
      margin: 1.5rem 0;
    }}
    .kpi {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1rem 1.2rem;
    }}
    .kpi-label {{ font-size: 0.85rem; color: var(--muted); }}
    .kpi-value {{ font-size: 1.6rem; font-weight: 700; color: var(--accent); margin-top: 0.25rem; }}
    section {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 1.25rem 1.5rem;
      margin-bottom: 1.5rem;
    }}
    h2 {{ margin-top: 0; color: var(--accent); font-size: 1.25rem; }}
    .data-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.92rem;
      margin-top: 0.75rem;
    }}
    .data-table th, .data-table td {{
      border: 1px solid var(--border);
      padding: 0.55rem 0.75rem;
      text-align: left;
    }}
    .data-table th {{ background: #eef3f9; color: var(--ink); }}
    .charts-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(460px, 1fr));
      gap: 1.25rem;
    }}
    .chart-card {{
      margin: 0;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 0.75rem;
      background: #fff;
    }}
    .chart-card img {{ width: 100%; height: auto; display: block; border-radius: 4px; }}
    .chart-card figcaption {{
      margin-top: 0.5rem;
      font-size: 0.88rem;
      color: var(--muted);
      font-weight: 600;
      text-align: center;
    }}
    footer {{
      text-align: center;
      color: var(--muted);
      font-size: 0.9rem;
      padding: 1rem 0 2rem;
    }}
  </style>
</head>
<body>
  <header>
    <div class="container">
      <h1>Level 1: Student Performance Analysis</h1>
      <p class="subtitle">Cognevance Technologies — Data Science &amp; Data Analytics | Prepared by Aniket Dhoke</p>
    </div>
  </header>

  <main class="container">
    <div class="kpi-grid">
      <div class="kpi"><div class="kpi-label">Total Students</div><div class="kpi-value">{overall['total_students']}</div></div>
      <div class="kpi"><div class="kpi-label">Mean Average Score</div><div class="kpi-value">{overall['mean_average_score']}</div></div>
      <div class="kpi"><div class="kpi-label">Mean Attendance</div><div class="kpi-value">{overall['mean_attendance_pct']}%</div></div>
      <div class="kpi"><div class="kpi-label">Pass Rate</div><div class="kpi-value">{overall['pass_rate_pct']}%</div></div>
      <div class="kpi"><div class="kpi-label">Attendance–Score r</div><div class="kpi-value">{corr['attendance_vs_score_pearson_r']}</div></div>
    </div>

    <section>
      <h2>Department Performance Summary</h2>
      {dept_html}
    </section>

    <section>
      <h2>Attendance Band Breakdown</h2>
      {band_html}
    </section>

    <section>
      <h2>Visualizations</h2>
      <div class="charts-grid">
        {chart_cards}
      </div>
    </section>

    <section>
      <h2>Key Learnings &amp; Gratitude</h2>
      <p>
        Working on this project highlighted how critical thorough data cleaning (deduplication, label standardization,
        and bounds validation) is before running statistical tests or building charts. Combining correlation analysis
        with clear visualizations made the impact of attendance, study hours, and support systems immediately actionable.
      </p>
      <p>
        Grateful to <strong>Cognevance Technologies</strong> for designing this practical, industry-oriented task track.
      </p>
    </section>
  </main>

  <footer>
    Cognevance Technologies — Level 1 Project &bull; Aniket Dhoke
  </footer>
</body>
</html>
"""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(html, encoding="utf-8")
    return output_path
