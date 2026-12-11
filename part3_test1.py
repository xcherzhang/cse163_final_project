"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module contains tests for the data processing, data analysis,
and visualization functions implemented in part3_data_processing.py
and part3_data_analysis.py. It uses sample NHANES survey data to
verify data transformations, descriptive statistics, comparisons
across survey periods, sample sizes, and visualization outputs.
"""

import os

import numpy as np
import pandas as pd

import part3_configuration as cfg
from part3_data_analysis import (rq1_analysis, rq1_visualization,
                                 rq2_analysis, rq2_visualization,
                                 rq3_analysis, rq3_difference,
                                 rq3_sample_size, rq3_visualization)
from part3_data_processing import (_filter_data, _replace_column_names,
                                   _replace_column_values, _categorize_age)
from part3_test_data import TEST, SURVEY_DATA


# test for part3_data_processing.py
def test_data_processing() -> None:
    """
    Test data filtering, column renaming, value recoding,
    and age categorization.
    """
    # test filter_data
    result = _filter_data(TEST, list(cfg.COLUMN_MAPPING.keys()))

    assert len(result.columns) == 9

    # test replace_column_names
    result = _replace_column_names(result, cfg.COLUMN_MAPPING)

    assert "Age (Not Categorized)" in result.columns
    assert "RIDAGEYR" not in result.columns

    # test replace_column_values & handling NaN values
    for column, mapping in cfg.VALUE_MAPPING.items():
        result = _replace_column_values(result, column, mapping)

    assert pd.isna(result.loc[5, "Education Level"])
    assert pd.isna(result.loc[6, "Education Level"])
    assert pd.isna(result.loc[4, "Supplement Intake"])
    assert pd.isna(result.loc[5, "Supplement Intake"])

    # test categorize_age and missing ages
    result = _categorize_age(result, cfg.AGE_BINS, cfg.AGE_LABELS)

    assert result.loc[0, "Age"] == "Infants (< 1 year)"
    assert result.loc[1, "Age"] == "Children (1-9 years)"
    assert result.loc[8, "Age"] == "Older Adults (60+ years)"
    assert pd.isna(result.loc[9, "Age"])


# tests for part3_data_analysis.py
def test_rq1_analysis() -> None:
    """
    Test supplement intake counts and prevalence calculations
    across demographic groups.
    """
    result = rq1_analysis(SURVEY_DATA["2021-2023"], ["Age", "Gender"])
    male = result[(result["Demographics"] == "Gender") &
                  (result["Group"] == "Male")]
    young = result[(result["Demographics"] == "Age") &
                   (result["Group"] == "Young Adults (20-24 years)")]

    assert len(male) == 1
    assert len(young) == 1

    male = male.iloc[0]
    young = young.iloc[0]

    # male responses: 1, 0, 1, with missing responses excluded
    assert male["Total Responses"] == 3
    assert male["Yes Responses"] == 2
    assert np.isclose(male["Prevalence"], 2 / 3 * 100)

    assert young["Total Responses"] == 2
    assert young["No Responses"] == 0
    assert np.isclose(young["Prevalence"], 2 / 2 * 100)


def test_rq1_visualization() -> None:
    """
    Test that the rq1_visualization function successfully
    generates a plot file.
    """
    if os.path.exists("rq1_test.png"):
        os.remove("rq1_test.png")

    df_rq1 = rq1_analysis(SURVEY_DATA["2021-2023"], ["Gender"])
    rq1_visualization(df_rq1, ["Gender"], "rq1_test.png")

    assert os.path.exists("rq1_test.png")


def test_rq2_analysis() -> None:
    """
    Test descriptive statistics of supplement intake across demographic groups.
    """
    result = rq2_analysis(SURVEY_DATA["2021-2023"],
                          ["Age", "Gender"], ["Vitamin C (mg)"])

    male = result[(result["Demographics"] == "Gender") &
                  (result["Group"] == "Male")]
    young = result[(result["Demographics"] == "Age") &
                   (result["Group"] == "Young Adults (20-24 years)")]

    assert len(male) == 1
    assert len(young) == 1

    male = male.iloc[0]
    young = young.iloc[0]

    # missing vitamin C measurement is excluded from the mean
    assert male["Total Responses"] == 3
    assert np.isclose(male["Mean Intake"], 200.0)

    assert np.isclose(young["Minimum Intake"], 50.0)
    assert np.isclose(young["Maximum Intake"], 100.0)


def test_rq2_visualization() -> None:
    """
    Test that the rq2_visualization function successfully
    generates a plot file.
    """
    if os.path.exists("rq2_test_calcium_(mg)_with_outliers.png"):
        os.remove("rq2_test_calcium_(mg)_with_outliers.png")

    rq2_visualization(SURVEY_DATA["2021-2023"], ["Gender"], ["Calcium (mg)"],
                      "rq2_test", show_outliers=True)

    assert os.path.exists("rq2_test_calcium_(mg)_with_outliers.png")


def test_rq3_analysis() -> None:
    """
    Test descriptive statistics and prevalence comparisons
    across two survey periods.
    """
    result = rq3_analysis(SURVEY_DATA, "Age",
                          ["Vitamin C (mg)", "Calcium (mg)"])

    adult_mask = result["Group"] == "Adults (25-59 years)"
    adult_2023 = result[(result["Survey Year"] == "2021-2023")
                        & (adult_mask)]
    adult_2020 = result[(result["Survey Year"] == "2017-2020")
                        & (adult_mask)]

    assert len(adult_2023) == 1
    assert len(adult_2020) == 1

    adult_2023 = adult_2023.iloc[0]
    adult_2020 = adult_2020.iloc[0]

    assert np.isclose(adult_2023["Prevalence"], 50.0)
    assert np.isclose(adult_2023["Mean Vitamin C (mg)"], 175.0)

    assert np.isclose(adult_2020["Prevalence"], 2 / 3 * 100)
    assert np.isclose(adult_2020["Mean Calcium (mg)"], 500.0)


def test_rq3_difference() -> None:
    """
    Test calculations of differences in supplement intake prevalence
    and nutrient intake between survey periods.
    """
    df_rq3 = rq3_analysis(SURVEY_DATA, "Age",
                          ["Vitamin C (mg)", "Magnesium (mg)"])
    result = rq3_difference(df_rq3, ["Vitamin C (mg)", "Magnesium (mg)"])

    adult = result[result["Group"] == "Adults (25-59 years)"]

    assert len(adult) == 1

    adult = adult.iloc[0]

    assert np.isclose(adult["Prevalence Difference"],
                      50.0 - (2 / 3 * 100))


def test_rq3_sample_size() -> None:
    """
    Test sample size calculations for supplement intake
    and nutrient measurements across survey periods.
    """
    result = rq3_sample_size(SURVEY_DATA, "Age",
                             ["Vitamin C (mg)", "Magnesium (mg)"])
    adult_mask = result["Group"] == "Adults (25-59 years)"
    adult_2023 = result[(result["Survey Year"] == "2021-2023") & (adult_mask)]
    adult_2020 = result[(result["Survey Year"] == "2017-2020") & (adult_mask)]

    assert adult_2023["Total Responses to Supplement Intake"].iloc[0] == 2
    assert adult_2023["Total Responses to Vitamin C (mg)"].iloc[0] == 2
    assert adult_2020["Total Responses to Supplement Intake"].iloc[0] == 3
    assert adult_2020["Total Responses to Magnesium (mg)"].iloc[0] == 2


def test_rq3_visualization() -> None:
    """
    Test that the RQ3 visualization function successfully
    generates a plot file.
    """
    if os.path.exists("rq3_test.png"):
        os.remove("rq3_test.png")

    df_rq3 = rq3_analysis(SURVEY_DATA, "Age", ["Calcium (mg)"])
    rq3_visualization(df_rq3, "Age", ["Calcium (mg)"], "rq3_test.png")

    assert os.path.exists("rq3_test.png")


def main() -> None:
    """
    Run all tests for part 3 data processing, analysis, and visualization.
    """
    test_data_processing()
    test_rq1_analysis()
    test_rq1_visualization()
    test_rq2_analysis()
    test_rq2_visualization()
    test_rq3_analysis()
    test_rq3_difference()
    test_rq3_sample_size()
    test_rq3_visualization()
    print("All tests passed!")


if __name__ == "__main__":
    main()
