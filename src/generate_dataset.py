"""Generate a realistic raw student performance dataset with intentional data quality issues."""

from pathlib import Path
import numpy as np
import pandas as pd


def generate_raw_dataset(
    output_path: Path,
    n_students: int = 500,
    seed: int = 42,
) -> pd.DataFrame:
    """Create a synthetic student academic performance dataset and save it to CSV."""
    rng = np.random.default_rng(seed)

    student_ids = [f"STU{i:04d}" for i in range(1, n_students + 1)]
    genders = rng.choice(["Male", "Female"], size=n_students, p=[0.52, 0.48])
    departments = rng.choice(
        ["Computer Science", "Data Science", "Electronics", "Mechanical", "Business"],
        size=n_students,
        p=[0.28, 0.24, 0.18, 0.15, 0.15],
    )
    semesters = rng.integers(1, 9, size=n_students)
    extracurricular = rng.choice(["Yes", "No"], size=n_students, p=[0.42, 0.58])
    parental_support = rng.choice(["Low", "Medium", "High"], size=n_students, p=[0.20, 0.50, 0.30])

    # Study hours and attendance drive academic performance
    study_hours = np.clip(rng.normal(15.5, 5.5, size=n_students), 2.0, 35.0).round(1)
    attendance = np.clip(rng.normal(81.0, 12.5, size=n_students), 38.0, 100.0).round(1)

    support_bonus = np.where(
        parental_support == "High", 4.5, np.where(parental_support == "Medium", 1.5, -2.0)
    )
    dept_math_offset = np.where(
        np.isin(departments, ["Computer Science", "Data Science"]), 3.5, 0.0
    )

    base_ability = (
        24.0
        + 0.48 * attendance
        + 0.72 * study_hours
        + support_bonus
        + rng.normal(0, 6.5, size=n_students)
    )

    math_score = np.clip(base_ability + dept_math_offset + rng.normal(0, 5.0, n_students), 15, 100).round(1)
    programming_score = np.clip(
        base_ability + np.where(departments == "Computer Science", 5.0, 0.0) + rng.normal(0, 6.0, n_students),
        15,
        100,
    ).round(1)
    statistics_score = np.clip(
        base_ability + np.where(departments == "Data Science", 5.0, 0.0) + rng.normal(0, 5.5, n_students),
        15,
        100,
    ).round(1)
    communication_score = np.clip(
        base_ability * 0.85 + np.where(extracurricular == "Yes", 6.0, 0.0) + rng.normal(8, 6.5, n_students),
        20,
        100,
    ).round(1)

    df = pd.DataFrame(
        {
            "student_id": student_ids,
            "gender": genders,
            "department": departments,
            "semester": semesters,
            "study_hours_per_week": study_hours,
            "attendance_pct": attendance,
            "math_score": math_score,
            "programming_score": programming_score,
            "statistics_score": statistics_score,
            "communication_score": communication_score,
            "extracurricular": extracurricular,
            "parental_support": parental_support,
        }
    )

    # Inject realistic data quality issues for cleaning demonstration
    # 1. Missing values (~3% across numeric & categorical columns)
    for col in ["attendance_pct", "math_score", "programming_score", "statistics_score", "study_hours_per_week"]:
        missing_idx = rng.choice(df.index, size=int(0.03 * n_students), replace=False)
        df.loc[missing_idx, col] = np.nan

    # 2. Inconsistent gender casing / abbreviations
    dirty_gender_idx = rng.choice(df.index, size=18, replace=False)
    dirty_map = {"Male": ["male", "M", "MALE"], "Female": ["female", "F", "FEMALE"]}
    for idx in dirty_gender_idx:
        val = df.loc[idx, "gender"]
        df.loc[idx, "gender"] = rng.choice(dirty_map[val])

    # 3. Whitespace in department names
    ws_idx = rng.choice(df.index, size=10, replace=False)
    df.loc[ws_idx, "department"] = "  " + df.loc[ws_idx, "department"] + " "

    # 4. Out-of-range anomalies
    df.loc[rng.choice(df.index, size=3, replace=False), "attendance_pct"] = [108.5, -4.0, 112.0]
    df.loc[rng.choice(df.index, size=3, replace=False), "math_score"] = [106.0, -8.0, 104.5]

    # 5. Exact duplicate rows
    dup_rows = df.sample(n=12, random_state=seed)
    df = pd.concat([df, dup_rows], ignore_index=True)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    project_root = Path(__file__).resolve().parent.parent
    raw_file = project_root / "data" / "raw" / "student_performance_raw.csv"
    generated = generate_raw_dataset(raw_file)
    print(f"Generated raw dataset: {raw_file} ({len(generated)} rows, {len(generated.columns)} columns)")
