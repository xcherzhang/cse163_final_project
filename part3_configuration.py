"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module defines configuration variables for the final project,
including data file paths, demographic and supplement variables,
column mappings, value mappings, and age categorization settings.
"""

import numpy as np

# global data files
DEMO_2021_2023 = "DEMO_L.xpt"
SUPL_2021_2023 = "DSQTOT_L.xpt"
DEMO_2017_2020 = "P_DEMO.xpt"
SUPL_2017_2020 = "P_DSQTOT.xpt"

# demographic and supplement intake variables of interest
DEMOGRAPHICS = ["Age", "Gender", "Race or Ethnicity", "Education Level"]
SUPPLEMENTS = ["Vitamin C (mg)", "Vitamin D (mcg)",
               "Calcium (mg)", "Magnesium (mg)"]

# define column mappings for renaming
COLUMN_MAPPING = {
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
VALUE_MAPPING = {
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
AGE_BINS = [0, 1, 10, 20, 25, 60, float('inf')]
AGE_LABELS = [
    "Infants (< 1 year)",
    "Children (1-9 years)",
    "Adolescents (10-19 years)",
    "Young Adults (20-24 years)",
    "Adults (25-59 years)",
    "Older Adults (60+ years)"
]
