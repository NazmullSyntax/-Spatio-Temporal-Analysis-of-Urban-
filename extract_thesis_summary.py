from pathlib import Path

import pandas as pd


PROJECT_DIR = Path(__file__).resolve().parent
OUTPUT_FILE = PROJECT_DIR / "THESIS_WRITING_MASTER_SUMMARY.md"


def dataframe_to_markdown(df, include_index=False):
    """Render a DataFrame as a Markdown table without optional dependencies."""
    table = df.copy()
    if include_index:
        table.insert(0, table.index.name or "", table.index)

    def format_cell(value):
        if pd.isna(value):
            return ""
        return str(value).replace("|", r"\|").replace("\r\n", "<br>").replace("\n", "<br>")

    headers = [format_cell(column) for column in table.columns]
    rows = [
        [format_cell(value) for value in row]
        for row in table.itertuples(index=False, name=None)
    ]
    separator = ["---"] * len(headers)
    lines = [
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join(separator) + " |",
    ]
    lines.extend("| " + " | ".join(row) + " |" for row in rows)
    return "\n".join(lines)


def safe_read_csv(path, max_rows=20):
    full_path = PROJECT_DIR / path
    if full_path.exists():
        df = pd.read_csv(full_path)
        return dataframe_to_markdown(df.head(max_rows), include_index=False)
    return f"*File not found: `{path}`*"


def safe_read_text(path, max_chars=4000):
    full_path = PROJECT_DIR / path
    if full_path.exists():
        with open(full_path, "r", encoding="utf-8", errors="ignore") as file:
            content = file.read()
            return content[:max_chars] + (
                "\n... [Truncated]" if len(content) > max_chars else ""
            )
    return f"*File not found: `{path}`*"


def main():
    summary_sections = []

    # 1. Header
    summary_sections.append("# THESIS WRITING MASTER DATA & RESULTS SUMMARY\n")
    summary_sections.append(
        "Consolidated summary of verified datasets, model validation metrics, "
        "scenario outputs, and methodological limitations.\n"
    )

    # 2. Master Dataset Overview
    summary_sections.append(
        "## 1. Master Dataset Overview "
        "(`01_data/master/dhaka_green_space_master.csv`)"
    )
    master_path = PROJECT_DIR / "01_data" / "master" / "dhaka_green_space_master.csv"
    if master_path.exists():
        df_master = pd.read_csv(master_path)
        summary_sections.append(f"- **Total Rows:** {len(df_master):,}")
        summary_sections.append(
            f"- **Unique Grid Cells:** {df_master['grid_id'].nunique():,}"
        )
        summary_sections.append(
            f"- **Study Years:** {sorted(df_master['Year'].unique().tolist())}"
        )
        summary_sections.append(
            f"- **Complete-case rows (all features valid):** "
            f"{len(df_master.dropna()):,}\n"
        )
        summary_sections.append("### Missing Values Summary:")
        missing_values = df_master.isnull().sum().to_frame("Missing_Count")
        summary_sections.append(
            dataframe_to_markdown(missing_values, include_index=True) + "\n"
        )

    # 3. Canonical Annual Descriptive Statistics
    summary_sections.append("## 2. Annual Descriptive Statistics (2000–2025)")
    summary_sections.append(
        safe_read_csv("06_final_output/year_descriptive_statistics.csv") + "\n"
    )

    # 4. Correlation and OLS Regression Results
    summary_sections.append("## 3. Correlation & Regression Analysis")
    summary_sections.append(
        "### Pearson Correlation (`03_results/tables/correlation_results.csv`):"
    )
    summary_sections.append(
        safe_read_csv("03_results/tables/correlation_results.csv") + "\n"
    )
    summary_sections.append(
        "### OLS Regression (`03_results/tables/regression_lst.txt`):"
    )
    summary_sections.append(
        "```text\n"
        + safe_read_text("03_results/tables/regression_lst.txt", 2500)
        + "\n```\n"
    )

    # 5. Baseline ML Models Comparison
    summary_sections.append(
        "## 4. Machine Learning Models Comparison "
        "(`06_final_output/FINAL_MODEL_COMPARISON.csv`)"
    )
    summary_sections.append(
        safe_read_csv("06_final_output/FINAL_MODEL_COMPARISON.csv") + "\n"
    )

    # 6. Verified STTN Spatial CV Metrics
    summary_sections.append(
        "## 5. Verified Leak-Free STTN Model Results "
        "(`06_final_output/verified_sttn_spatial_metrics.csv`)"
    )
    summary_sections.append(
        safe_read_csv("06_final_output/verified_sttn_spatial_metrics.csv") + "\n"
    )

    # 7. 2030 LST Scenario and Backtest Results
    summary_sections.append("## 6. 2030 LST Prediction Scenario & Backtest")
    summary_sections.append(
        "### 2030 Backtest Metrics "
        "(`06_final_output/2030_scenario_backtest.csv`):"
    )
    summary_sections.append(
        safe_read_csv("06_final_output/2030_scenario_backtest.csv") + "\n"
    )
    summary_sections.append(
        "### 2030 Scenario Summary "
        "(`06_final_output/2030_scenario_summary.json`):"
    )
    summary_sections.append(
        "```json\n"
        + safe_read_text("06_final_output/2030_scenario_summary.json", 2500)
        + "\n```\n"
    )

    # 8. Exploratory Health and Economic Estimates
    summary_sections.append("## 7. Exploratory Health & Economic Burden Tables")
    summary_sections.append(
        "### Health Burden (`03_results/tables/health_burden.csv`):"
    )
    summary_sections.append(
        safe_read_csv("03_results/tables/health_burden.csv") + "\n"
    )
    summary_sections.append(
        "### Economic Burden 2030 "
        "(`03_results/tables/economic_burden_2030.csv`):"
    )
    summary_sections.append(
        safe_read_csv("03_results/tables/economic_burden_2030.csv") + "\n"
    )

    # 9. Audit Corrections and Methodological Notes
    summary_sections.append(
        "## 8. Important Audit Corrections & Limitations "
        "(`06_final_output/correction_summary.json`)"
    )
    summary_sections.append(
        "```json\n"
        + safe_read_text("06_final_output/correction_summary.json", 3000)
        + "\n```\n"
    )

    # 10. Existing Paper Abstract and Conclusion
    summary_sections.append(
        "## 9. Existing Draft Reference "
        "(`FINAL_RESEARCH_PAPER.md` - First 3000 chars)"
    )
    summary_sections.append(safe_read_text("FINAL_RESEARCH_PAPER.md", 3000) + "\n")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(summary_sections))

    print(
        "Success! All available project summaries have been extracted to: "
        f"{OUTPUT_FILE}"
    )


if __name__ == "__main__":
    main()
