"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This is the main script for the final project part 3. It orchestrates
the data processing, analysis, and visualization steps by calling functions
from the part3_data_processing and part3_data_analysis modules. It loads
the NHANES survey data, prepares it for analysis, and generates results
for the three research questions, including prevalence of supplement intake,
mean supplement intake, and differences between survey periods.
"""

# import libraries and functions for data analysis
import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_analysis import (rq1_analysis, rq1_visualization,
                                 rq2_analysis, rq2_visualization,
                                 rq3_analysis, rq3_difference,
                                 rq3_sample_size, rq3_visualization)


def main():
    df_2023 = prepare_data(cfg.DEMO2023, cfg.SUPL2023)
    df_2020 = prepare_data(cfg.DEMO2020, cfg.SUPL2020)

    # rq1 analysis and visualization
    df_rq1 = rq1_analysis(df_2023, cfg.demographics)
    df_rq1.to_csv("rq1_analysis_results.csv", index=False)

    rq1_visualization(df_rq1, cfg.demographics, year="2021-2023")

    # rq2 analysis and visualization
    df_rq2 = rq2_analysis(df_2023, cfg.demographics, cfg.supplements)
    df_rq2.to_csv("rq2_analysis_results.csv", index=False)

    # visualize with outliers
    rq2_visualization(df_2023, cfg.demographics, cfg.supplements,
                      year="2021-2023", outlier=True)
    # visualize without outliers
    rq2_visualization(df_2023, cfg.demographics, cfg.supplements,
                      year="2021-2023", outlier=False)

    # rq3 analysis and visualization
    survey_data = {"2021-2023": df_2023,
                   "2017-2020": df_2020}
    df_rq3 = rq3_analysis(survey_data, "Age", cfg.supplements)
    df_diff = rq3_difference(df_rq3, cfg.supplements)
    df_diff.to_csv("rq3_analysis_results.csv", index=False)

    rq3_visualization(df_rq3, "Age", cfg.supplements)

    df_sample_size = rq3_sample_size(survey_data, "Age", cfg.supplements)
    df_sample_size.to_csv("rq3_sample_size.csv", index=False)


if __name__ == "__main__":
    main()
