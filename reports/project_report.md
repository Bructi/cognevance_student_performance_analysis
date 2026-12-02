# Student Performance Analysis — Project Report

**Organization:** Cognevance Technologies  
**Domain:** Data Science & Data Analytics (Level 1 — Easy)  
**Prepared By:** Aniket Dhoke  
**Repository:** `cognevance_student_performance_analysis`  

---

## 1. Executive Summary

This project analyzes academic performance, attendance, and study habits across **500 unique students** spanning five academic departments (`Computer Science`, `Data Science`, `Mechanical`, `Electronics`, and `Business`) and eight semesters. After cleaning 512 raw records (removing 12 duplicates, correcting 6 out-of-range anomalies, and imputing 81 missing values), exploratory and statistical analysis reveals a **strong, statistically significant positive relationship between attendance and academic scores** (Pearson $r = 0.5417$, $p = 1.81 \times 10^{-39}$). Students with **Excellent attendance (90–100%)** average **83.90** with a **100.0% pass rate**, whereas **At-Risk students (<60% attendance)** average **62.81** with an **82.35% pass rate**.

---

## 2. Dataset & Data Cleaning Summary

- **Raw Dataset:** `data/raw/student_performance_raw.csv` (512 rows, 12 columns)
- **Cleaned Dataset:** `data/processed/student_performance_cleaned.csv` and `.xlsx` (500 rows, 17 columns including engineered features)

| Cleaning Step | Outcome |
|---|---|
| Duplicate records removed | 12 rows |
| Out-of-range values corrected (`< 0` or `> 100`) | 6 entries |
| Missing numeric values imputed (department median) | 81 values |
| Categorical normalization | Standardized `gender` (`Male`/`Female`) and trimmed whitespace in `department`, `extracurricular`, `parental_support` |
| Engineered features added | `average_score`, `total_score`, `grade`, `attendance_band`, `pass_status` |

---

## 3. Exploratory Data Analysis

### 3.1 Overall Metrics
- **Total Students:** 500
- **Mean Average Score:** 76.79 (Median: 77.39, Std Dev: 9.78, Range: 47.00 – 98.80)
- **Mean Attendance:** 81.05%
- **Mean Study Hours / Week:** 15.78 hours
- **Overall Pass Rate ($\ge 50$):** 99.20% (496 Pass, 4 Fail)

### 3.2 Subject-Wise Performance
| Subject | Mean | Median | Std Dev | Min | Max |
|---|---:|---:|---:|---:|---:|
| Mathematics | 77.54 | 77.95 | 11.08 | 44.0 | 100.0 |
| Programming | 77.41 | 77.35 | 11.53 | 31.8 | 100.0 |
| Statistics | 76.83 | 77.35 | 11.41 | 44.6 | 100.0 |
| Communication | 75.39 | 75.85 | 10.95 | 41.0 | 100.0 |

### 3.3 Department-Wise Performance
| Department | Students | Avg Score | Avg Attendance (%) | Avg Study Hours | Pass Rate (%) |
|---|---:|---:|---:|---:|---:|
| Computer Science | 143 | 78.15 | 81.87 | 15.41 | 100.00 |
| Data Science | 121 | 77.52 | 81.01 | 15.47 | 99.17 |
| Mechanical | 74 | 76.97 | 81.77 | 16.40 | 98.65 |
| Electronics | 77 | 75.60 | 79.35 | 16.89 | 98.70 |
| Business | 85 | 74.41 | 80.63 | 15.29 | 98.82 |

### 3.4 Grade Distribution
- **A+ ($\ge 90$):** 44 students (8.8%)
- **A (80–89.9):** 150 students (30.0%)
- **B (70–79.9):** 186 students (37.2%)
- **C (60–69.9):** 94 students (18.8%)
- **D (50–59.9):** 22 students (4.4%)
- **F (< 50):** 4 students (0.8%)

---

## 4. Attendance vs. Academic Score Relationship

| Attendance Band | Students | Avg Score | Median Score | Pass Rate (%) |
|---|---:|---:|---:|---:|
| Excellent (90–100%) | 125 | 83.90 | 83.65 | 100.00 |
| Good (75–89%) | 221 | 77.16 | 77.72 | 100.00 |
| Average (60–74%) | 137 | 71.45 | 72.50 | 99.27 |
| At-Risk (< 60%) | 17 | 62.81 | 64.70 | 82.35 |

- **Pearson Correlation ($r$):** `0.5417` ($p = 1.81 \times 10^{-39}$)
- **Spearman Rank Correlation ($\rho$):** `0.5333` ($p = 4.36 \times 10^{-38}$)
- **Linear Regression:** $\text{Score} = 0.4696 \times \text{Attendance} + 38.7337$ ($R^2 = 0.2934$)
- **Study Hours vs. Score Correlation ($r$):** `0.3790` ($p = 1.58 \times 10^{-18}$)

Every **10 percentage point increase in attendance** is associated with an average **~4.70-point increase** in overall academic score.

---

## 5. Visualizations Generated

All charts are saved in `outputs/charts/`:
1. `01_department_avg_scores.png` — Bar graph comparing average scores across departments
2. `02_subject_avg_scores.png` — Bar graph comparing mean scores across all four subjects
3. `03_score_and_attendance_histograms.png` — Histograms with KDE curves for scores and attendance
4. `04_grade_and_attendance_pie_charts.png` — Pie charts of grade distribution and attendance bands
5. `05_attendance_vs_score_scatter.png` — Scatter plot with linear regression fit and pass/fail highlight
6. `06_attendance_band_and_semester_trends.png` — Boxplot by attendance band & semester-wise trend lines
7. `07_correlation_heatmap.png` — Correlation heatmap across study hours, attendance, and subject scores

---

## 6. Key Insights & Recommendations

1. **Attendance Early-Warning System:** Students below 60% attendance account for the sharpest drop in average score (62.81 vs. 83.90 for Excellent attendance) and the lowest pass rate (82.35%). Flagging students who drop below 75% mid-semester enables timely mentoring before exams.
2. **Communication Skill Support:** Communication has the lowest subject mean (75.39) compared to technical subjects (Math 77.54, Programming 77.41). Integrating presentation workshops and peer-review sessions can lift overall averages.
3. **Structured Study Habits:** Weekly study hours positively correlate with performance ($r = 0.3790$). Encouraging consistent 15+ hours/week study plans—especially for Business and Electronics cohorts—can help close the 3.74-point gap with Computer Science.

---

## 7. Reflection, Key Learnings & Gratitude

Building this analysis end-to-end taught me how much value lies in disciplined preprocessing before any charting begins. Cleaning duplicates, standardizing categorical labels, and validating numeric bounds ensured that every summary table and regression line reflects genuine patterns rather than data noise. Translating those numbers into clear visual stories—bar charts, histograms, pie charts, and regression plots—also sharpened my ability to communicate findings concisely.

I extend my sincere thanks to **Cognevance Technologies** for putting together this practical, hands-on project track and encouraging clean documentation and reproducible workflows.

*Prepared with appreciation by **Aniket Dhoke**.*
