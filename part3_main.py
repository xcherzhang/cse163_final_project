"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This is the main execution script for the final project.
It coordinates data preparation, data analysis, and visualization
for the three research questions (RQ1-3) using functions
from the data processing and data analysis modules.

The script generates CSV files and visualizations summarizing
supplement intake prevalence, descriptive statistics, and
differences between survey periods.
"""

import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_analysis import (rq1_analysis, rq1_visualization,
                                 rq2_analysis, rq2_visualization,
                                 rq3_analysis, rq3_difference,
                                 rq3_sample_size, rq3_visualization)


def main() -> None:
    """
    Execute data preparation, analysis, and visualization
    for all three research questions (RQ1-3).
    """
    df_2023 = prepare_data(cfg.DEMO_2021_2023, cfg.SUPL_2021_2023)
    df_2020 = prepare_data(cfg.DEMO_2017_2020, cfg.SUPL_2017_2020)

    # RQ1: supplement intake prevalence
    df_rq1 = rq1_analysis(df_2023, cfg.DEMOGRAPHICS)
    df_rq1.to_csv("rq1_analysis_results.csv", index=False)

    rq1_visualization(df_rq1, cfg.DEMOGRAPHICS,
                      "rq1_prevalence_by_demographics.png")

    # RQ2: descriptive statistics of supplement intake
    df_rq2 = rq2_analysis(df_2023, cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS)
    df_rq2.to_csv("rq2_analysis_results.csv", index=False)

    # generate box plots with outliers
    rq2_visualization(df_2023, cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS, "rq2",
                      show_outliers=True)
    # generate box plots without outliers
    rq2_visualization(df_2023, cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS, "rq2",
                      show_outliers=False)

    # RQ3: differences in supplement intake between survey periods
    survey_data = {"2017-2020": df_2020,
                   "2021-2023": df_2023}
    df_rq3 = rq3_analysis(survey_data, "Age", cfg.SUPPLEMENTS)
    df_diff = rq3_difference(df_rq3, cfg.SUPPLEMENTS)
    df_diff.to_csv("rq3_analysis_results.csv", index=False)

    rq3_visualization(df_rq3, "Age", cfg.SUPPLEMENTS,
                      "rq3_survey_period_difference.png")

    df_sample_size = rq3_sample_size(survey_data, "Age", cfg.SUPPLEMENTS)
    df_sample_size.to_csv("rq3_sample_size.csv", index=False)


if __name__ == "__main__":
    main()
