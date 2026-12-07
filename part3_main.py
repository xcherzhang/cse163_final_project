"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

"""

# import libraries
import numpy as np

# import functions
from part3_data_processing import (load_data, filter_data,
                                   replace_column_names,
                                   replace_column_values,
                                   categorize_age)
from part3_data_analysis import (rq1_analysis, rq1_visualization,
                                 rq2_analysis, rq2_visualization,
                                 rq3_analysis, rq3_difference,
                                 rq3_visualization)

# global data files
DEMO2023 = "DEMO_L.xpt"
SUPL2023 = "DSQTOT_L.xpt"
DEMO2020 = "P_DEMO.xpt"
SUPL2020 = "P_DSQTOT.xpt"

# demographic and supplement and supplement intake columns of interest
demographics = ["Age", "Gender", "Race or Ethnicity", "Education Level"]
supplements = ["Vitamin C (mg)", "Vitamin D (mcg)",
               "Calcium (mg)", "Magnesium (mg)"]

# define column mappings for renaming
column_mapping = {
    "RIDAGEYR": "Age (Not Categorized)",
    "RIAGENDR": "Gender",
    "RIDRETH3": "Race or Ethnicity",
    "DMDEDUC2": "Education Level",
    "DSD010": "Supplement Intake",
    "DSQTVC": "Vitamin C (mg)",
    "DSQTVD": "Vitamin D (mcg)",
    "DSQTCALC": "Calcium (mg)",
    "DSQTMAGN": "Magnesium (mg)"
}

# define value mappings for replacing coded values with descriptive labels
value_mapping = {
    "Gender": {1: "Male", 2: "Female"},
    "Race or Ethnicity": {
        1: "Mexican American",
        2: "Other Hispanic",
        3: "Non-Hispanic White",
        4: "Non-Hispanic Black",
        6: "Non-Hispanic Asian",
        7: "Other Race (Including Multi-Racial)"
    },
    "Education Level": {
        1: "Less than 9th Grade",
        2: "9-11th Grade (Includes 12th Grade with No Diploma)",
        3: "High School Graduate, GED or Equivalent",
        4: "Some College or AA Degree",
        5: "College Graduate or Above",
        7: np.nan,  # Refused
        9: np.nan   # Don't Know
    },
    "Supplement Intake": {
        1: 1,       # Yes
        2: 0,       # No
        7: np.nan,  # Refused
        9: np.nan   # Don't Know
    }
}

# define age bins and labels for categorization
age_bins = [-1, 1, 10, 20, 25, 60, float('inf')]
age_labels = [
    'Infants (< 1 year)',
    'Children (1-9 years)',
    'Adolescents (10-19 years)',
    'Young Adults (20-24 years)',
    'Adults (25-59 years)',
    'Older Adults (60+ years)'
]


def main():
    # load and merge datasets
    merged_2023 = load_data(DEMO2023, SUPL2023)
    merged_2020 = load_data(DEMO2020, SUPL2020)

    # filter datasets to keep only columns of interest
    columns_of_interest = list(column_mapping.keys())
    filtered_2023 = filter_data(merged_2023, columns_of_interest)
    filtered_2020 = filter_data(merged_2020, columns_of_interest)

    # replace column names
    df_2023 = replace_column_names(filtered_2023, column_mapping)
    df_2020 = replace_column_names(filtered_2020, column_mapping)

    # replace column values
    for column, mapping in value_mapping.items():
        df_2023 = replace_column_values(df_2023, column, mapping)
        df_2020 = replace_column_values(df_2020, column, mapping)

    # categorize age into defined groups
    df_2023 = categorize_age(df_2023, age_bins, age_labels)
    df_2020 = categorize_age(df_2020, age_bins, age_labels)

    # rq1 analysis and visualization
    # df_rq1 = rq1_analysis(df_2023, demographics)
    # print(df_rq1)
    # rq1_visualization(df_rq1, demographics, year="2021-2023")

    # rq2 analysis and visualization
    # df_rq2 = rq2_analysis(df_2023, demographics, supplements)
    # print(df_rq2)
    # visualize with outliers
    # rq2_visualization(df_2023, demographics, supplements,
    #                   year="2021-2023", outlier=True)
    # visualize without outliers
    # rq2_visualization(df_2023, demographics, supplements,
    #                   year="2021-2023", outlier=False)

    # rq3 analysis and visualization
    survey_data = {"2021-2023": df_2023,
                   "2017-2020": df_2020}
    df_rq3 = rq3_analysis(survey_data, "Age", supplements)
    df_diff = rq3_difference(df_rq3, supplements)
    print(df_diff)
    rq3_visualization(df_rq3, "Age", supplements)


if __name__ == "__main__":
    main()
