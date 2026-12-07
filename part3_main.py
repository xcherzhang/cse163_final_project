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

# import libraries
import numpy as np
import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_processing import (load_data, filter_data,
                                   replace_column_names,
                                   replace_column_values,
                                   categorize_age)
from part3_data_analysis import (rq1_analysis, rq1_visualization,
                                 rq2_analysis, rq2_visualization,
                                 rq3_analysis, rq3_difference,
                                 rq3_visualization)


def main():
    df_2023 = prepare_data(cfg.DEMO2023, cfg.SUPL2023)
    df_2020 = prepare_data(cfg.DEMO2020, cfg.SUPL2020)

    # rq1 analysis and visualization
    df_rq1 = rq1_analysis(df_2023, cfg.demographics)
    print("RQ1: Prevalence of Supplement Intake by Demographics (2021-2023)")
    print(df_rq1)
    rq1_visualization(df_rq1, cfg.demographics, year="2021-2023")

    # rq2 analysis and visualization
    df_rq2 = rq2_analysis(df_2023, cfg.demographics, cfg.supplements)
    print("\nRQ2: Mean Supplement Intake by Demographics (2021-2023)")
    print(df_rq2)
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
    print("\nRQ3: Mean Supplement Intake Differences"
          " by Age Group (2021-2023 vs 2017-2020)")
    print(df_diff)
    rq3_visualization(df_rq3, "Age", cfg.supplements)


if __name__ == "__main__":
    main()
