"""Visualization suite for Student Performance Analysis."""

from pathlib import Path
from typing import Any
import matplotlib
matplotlib.use("Agg")
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats

from src.data_cleaning import SCORE_COLUMNS


sns.set_theme(style="whitegrid", context="notebook")
PALETTE = ["#1f4e78", "#2e75b6", "#4bacc6", "#8064a2", "#f79646", "#c0504d"]


def _save_fig(fig: Figure, output_dir: Path, filename: str) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / filename
    fig.savefig(path, dpi=180, bbox_inches="tight")
    plt.close(fig)
    return path


def generate_all_charts(df: pd.DataFrame, output_dir: Path) -> list[Path]:
    """Generate all required bar graphs, histograms, pie charts, and relationship plots."""
    saved_paths: list[Path] = []

    # 1. Bar Graph: Average Score by Department
    dept_avg = (
        df.groupby("department", as_index=False)
        .agg(average_score=("average_score", "mean"))
        .sort_values(by="average_score", ascending=False)
    )
    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.bar(dept_avg["department"], dept_avg["average_score"], color=PALETTE[: len(dept_avg)])
    ax.set_title("Average Academic Score by Department", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Department", fontsize=11)
    ax.set_ylabel("Average Score (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, height + 1.2, f"{height:.1f}", ha="center", va="bottom", fontsize=10, fontweight="bold")
    plt.xticks(rotation=15, ha="right")
    saved_paths.append(_save_fig(fig, output_dir, "01_department_avg_scores.png"))

    # 2. Bar Graph: Subject-Wise Average Scores
    subj_means = df[SCORE_COLUMNS].mean().sort_values(ascending=False)
    labels = [c.replace("_score", "").title() for c in subj_means.index]
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(labels, subj_means.to_numpy(dtype=float), color=["#2e75b6", "#4bacc6", "#1f4e78", "#8064a2"])
    ax.set_title("Subject-Wise Average Student Scores", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Subject", fontsize=11)
    ax.set_ylabel("Mean Score (out of 100)", fontsize=11)
    ax.set_ylim(0, 100)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2, height + 1.2, f"{height:.1f}", ha="center", va="bottom", fontsize=10, fontweight="bold")
    saved_paths.append(_save_fig(fig, output_dir, "02_subject_avg_scores.png"))

    # 3. Histograms: Average Score & Attendance Distribution
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    sns.histplot(data=df, x="average_score", bins=20, kde=True, color="#2e75b6", ax=axes[0])
    axes[0].axvline(df["average_score"].mean(), color="#c0504d", linestyle="--", linewidth=1.8, label=f"Mean: {df['average_score'].mean():.1f}")
    axes[0].set_title("Distribution of Average Scores", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Average Score")
    axes[0].set_ylabel("Number of Students")
    axes[0].legend()

    sns.histplot(data=df, x="attendance_pct", bins=20, kde=True, color="#4bacc6", ax=axes[1])
    axes[1].axvline(df["attendance_pct"].mean(), color="#c0504d", linestyle="--", linewidth=1.8, label=f"Mean: {df['attendance_pct'].mean():.1f}%")
    axes[1].set_title("Distribution of Attendance (%)", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Attendance (%)")
    axes[1].set_ylabel("Number of Students")
    axes[1].legend()
    fig.suptitle("Score and Attendance Histograms", fontsize=15, fontweight="bold", y=1.02)
    saved_paths.append(_save_fig(fig, output_dir, "03_score_and_attendance_histograms.png"))

    # 4. Pie Charts: Grade Distribution & Attendance Bands
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    grade_counts = df["grade"].value_counts().reindex(["A+", "A", "B", "C", "D", "F"]).dropna()
    grade_counts = grade_counts[grade_counts > 0]
    axes[0].pie(
        grade_counts.values,
        labels=grade_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=PALETTE[: len(grade_counts)],
        pctdistance=0.78,
    )
    axes[0].set_title("Student Grade Distribution", fontsize=13, fontweight="bold")

    band_counts = df["attendance_band"].value_counts()
    axes[1].pie(
        band_counts.values,
        labels=band_counts.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=["#2e75b6", "#4bacc6", "#f79646", "#c0504d"][: len(band_counts)],
        pctdistance=0.78,
    )
    axes[1].set_title("Attendance Band Breakdown", fontsize=13, fontweight="bold")
    fig.suptitle("Categorical Breakdown: Grades & Attendance Bands", fontsize=15, fontweight="bold", y=1.02)
    saved_paths.append(_save_fig(fig, output_dir, "04_grade_and_attendance_pie_charts.png"))

    # 5. Scatter + Regression: Attendance vs Average Score
    fig, ax = plt.subplots(figsize=(9, 6))
    sns.scatterplot(
        data=df,
        x="attendance_pct",
        y="average_score",
        hue="pass_status",
        palette={"Pass": "#2e75b6", "Fail": "#c0504d"},
        alpha=0.75,
        s=55,
        ax=ax,
    )
    linreg: Any = stats.linregress(df["attendance_pct"], df["average_score"])
    x_line = np.linspace(df["attendance_pct"].min(), df["attendance_pct"].max(), 100)
    y_line = linreg.slope * x_line + linreg.intercept
    ax.plot(
        x_line,
        y_line,
        color="#1f4e78",
        linewidth=2.2,
        label=f"Trend: y = {linreg.slope:.2f}x + {linreg.intercept:.1f} (r = {linreg.rvalue:.3f}, R² = {linreg.rvalue**2:.3f})",
    )
    ax.set_title("Relationship Between Attendance and Academic Score", fontsize=14, fontweight="bold", pad=12)
    ax.set_xlabel("Attendance (%)", fontsize=11)
    ax.set_ylabel("Average Academic Score", fontsize=11)
    ax.legend(loc="upper left", frameon=True)
    saved_paths.append(_save_fig(fig, output_dir, "05_attendance_vs_score_scatter.png"))

    # 6. Attendance Band Performance & Semester Trend
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    band_order = ["At-Risk (<60%)", "Average (60-74%)", "Good (75-89%)", "Excellent (90-100%)"]
    present_order = [b for b in band_order if b in df["attendance_band"].unique()]
    sns.boxplot(data=df, x="attendance_band", y="average_score", order=present_order, palette="Blues", ax=axes[0], hue="attendance_band", legend=False)
    axes[0].set_title("Average Score by Attendance Band", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Attendance Band")
    axes[0].set_ylabel("Average Score")
    axes[0].tick_params(axis="x", rotation=15)

    sem_df = df.groupby("semester", as_index=False)[["average_score", "attendance_pct"]].mean()
    axes[1].plot(sem_df["semester"], sem_df["average_score"], marker="o", linewidth=2.2, color="#1f4e78", label="Avg Score")
    axes[1].plot(sem_df["semester"], sem_df["attendance_pct"], marker="s", linewidth=2.2, color="#4bacc6", linestyle="--", label="Avg Attendance (%)")
    axes[1].set_title("Performance & Attendance Trend Across Semesters", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Semester")
    axes[1].set_ylabel("Score / Attendance (%)")
    axes[1].set_xticks(sem_df["semester"])
    axes[1].legend()
    saved_paths.append(_save_fig(fig, output_dir, "06_attendance_band_and_semester_trends.png"))

    # 7. Correlation Heatmap
    corr_cols = ["study_hours_per_week", "attendance_pct", *SCORE_COLUMNS, "average_score"]
    corr_matrix = df[corr_cols].corr().round(2)
    fig, ax = plt.subplots(figsize=(9, 7))
    sns.heatmap(corr_matrix, annot=True, cmap="YlGnBu", fmt=".2f", linewidths=0.5, ax=ax)
    ax.set_title("Correlation Matrix: Study Habits, Attendance & Scores", fontsize=14, fontweight="bold", pad=12)
    saved_paths.append(_save_fig(fig, output_dir, "07_correlation_heatmap.png"))

    # 8. Parental Support & Extracurricular Impact
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    support_order = ["Low", "Medium", "High"]
    support_df = (
        df.groupby("parental_support", as_index=False)
        .agg(average_score=("average_score", "mean"))
        .set_index("parental_support")
        .reindex([s for s in support_order if s in df["parental_support"].unique()])
        .reset_index()
    )
    bars_sup = axes[0].bar(
        support_df["parental_support"],
        support_df["average_score"].to_numpy(dtype=float),
        color=["#c0504d", "#f79646", "#2e75b6"][: len(support_df)],
    )
    axes[0].set_title("Average Score by Parental Support", fontsize=13, fontweight="bold")
    axes[0].set_xlabel("Parental Support")
    axes[0].set_ylabel("Average Score")
    axes[0].set_ylim(0, 100)
    for bar in bars_sup:
        h = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width() / 2, h + 1.2, f"{h:.1f}", ha="center", va="bottom", fontweight="bold")

    extra_df = (
        df.groupby("extracurricular", as_index=False)
        .agg(
            average_score=("average_score", "mean"),
            communication_score=("communication_score", "mean"),
        )
        .sort_values(by="extracurricular")
    )
    x_pos = np.arange(len(extra_df))
    width = 0.35
    b1 = axes[1].bar(x_pos - width / 2, extra_df["average_score"].to_numpy(dtype=float), width, label="Average Score", color="#1f4e78")
    b2 = axes[1].bar(x_pos + width / 2, extra_df["communication_score"].to_numpy(dtype=float), width, label="Communication Score", color="#4bacc6")
    axes[1].set_title("Extracurricular Participation Impact", fontsize=13, fontweight="bold")
    axes[1].set_xlabel("Extracurricular Participation")
    axes[1].set_ylabel("Mean Score")
    axes[1].set_xticks(x_pos)
    axes[1].set_xticklabels(extra_df["extracurricular"])
    axes[1].set_ylim(0, 100)
    axes[1].legend()
    for bar in [*b1, *b2]:
        h = bar.get_height()
        axes[1].text(bar.get_x() + bar.get_width() / 2, h + 1.0, f"{h:.1f}", ha="center", va="bottom", fontsize=9, fontweight="bold")

    fig.suptitle("Impact of Parental Support & Extracurricular Activities", fontsize=15, fontweight="bold", y=1.02)
    saved_paths.append(_save_fig(fig, output_dir, "08_support_and_extracurricular_impact.png"))

    return saved_paths
