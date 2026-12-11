"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module contains sample NHANES datasets and variables for test modules.
"""

import numpy as np
import pandas as pd


TEST = pd.DataFrame({
    "SEQN": range(1, 11),
    "RIDAGEYR": [0, 1, 9, 10, 19, 20, 25, 59, 60, np.nan],
    "RIAGENDR": [1, 2, 1, 2, 1, 2, 1, 2, 1, 2],
    "RIDRETH3": [1, 2, 3, 4, 6, 7, 1, 2, np.nan, 3],
    "DMDEDUC2": [1, 2, 3, 4, 5, 7, 9, 1, 2, np.nan],
    "DSD010": [1, 2, 1, 2, 7, 9, 1, 2, np.nan, 1],
    "DSQTVC": [100, 0, 50, 0, 200, np.nan, 150, 0, 300, 100],
    "DSQTVD": [10, 0, 5, 0, 20, 15, np.nan, 0, 30, 10],
    "DSQTCALC": [500, 0, 250, 0, 1000, 750, 500, np.nan, 1500, 500],
    "DSQTMAGN": [100, 0, 50, 0, 200, 150, 100, 0, np.nan, 100],
    "RANDOM_COLUMN": range(0, 10)
    })

TEST_2023 = pd.DataFrame({
    "Age": [
        "Young Adults (20-24 years)",
        "Young Adults (20-24 years)",
        "Adults (25-59 years)",
        "Adults (25-59 years)",
        "Older Adults (60+ years)",
        "Older Adults (60+ years)",
        "Adults (25-59 years)",
        np.nan
    ],
    "Gender": [
        "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female"
    ],
    "Race or Ethnicity": [
        "Mexican American",
        "Other Hispanic",
        "Non-Hispanic White",
        "Non-Hispanic Black",
        "Non-Hispanic Asian",
        "Other Race (Including Multi-Racial)",
        np.nan,
        "Mexican American"
    ],
    "Education Level": [
        "Less than 9th Grade",
        "9-11th Grade (Includes 12th Grade with No Diploma)",
        "High School Graduate, GED or Equivalent",
        "Some College or AA Degree",
        "College Graduate or Above",
        np.nan,
        "Some College or AA Degree",
        "College Graduate or Above"
    ],
    "Supplement Intake": [1, 1, 0, 1, 1, 0, np.nan, 0],
    "Vitamin C (mg)": [100, 50, 200, 150, 300, 250, np.nan, 0],
    "Vitamin D (mcg)": [10, 5, 20, 15, 30, 25, np.nan, 0],
    "Calcium (mg)": [500, 250, 1000, 750, 1500, 1250, np.nan, 0],
    "Magnesium (mg)": [50, 50, 100, 50, 300, 250, np.nan, 0]
})

TEST_2020 = pd.DataFrame({
    "Age": [
        "Young Adults (20-24 years)",
        "Young Adults (20-24 years)",
        "Adults (25-59 years)",
        "Adults (25-59 years)",
        "Older Adults (60+ years)",
        "Older Adults (60+ years)",
        "Adults (25-59 years)",
        np.nan
    ],
    "Gender": [
        "Male", "Female", "Male", "Female",
        "Male", "Female", "Male", "Female"
    ],
    "Race or Ethnicity": [
        "Mexican American",
        "Other Hispanic",
        "Non-Hispanic White",
        "Non-Hispanic Black",
        "Non-Hispanic Asian",
        "Other Race (Including Multi-Racial)",
        np.nan,
        "Mexican American"
    ],
    "Education Level": [
        "Less than 9th Grade",
        "9-11th Grade (Includes 12th Grade with No Diploma)",
        "High School Graduate, GED or Equivalent",
        "Some College or AA Degree",
        "College Graduate or Above",
        np.nan,
        "Some College or AA Degree",
        "College Graduate or Above"
    ],
    "Supplement Intake": [1, 0, 1, 1, 0, 1, 0, np.nan],
    "Vitamin C (mg)": [80, 40, 120, 80, 160, 120, np.nan, 0],
    "Vitamin D (mcg)": [8, 4, 12, 8, 16, 12, np.nan, 0],
    "Calcium (mg)": [400, 200, 600, 400, 800, 600, np.nan, 0],
    "Magnesium (mg)": [80, 40, 120, 80, 160, 120, np.nan, 0]
})

SURVEY_DATA = {"2021-2023": TEST_2023,
               "2017-2020": TEST_2020}
