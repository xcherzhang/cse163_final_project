"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

"""

import numpy as np


column_mapping = {
    "RIDAGEYR": "Age",
    "RIAGENDR": "Gender",
    "RIDRETH3": "Race/Ethnicity",
    "DMDEDUC2": "Education Level",
    "DSD010": "Supplement Intake",
    "DSQTVC": "Vitamin C (mg)",
    "DSQTVD": "Vitamin D (mcg)",
    "DSQTCALC": "Calcium (mg)",
    "DSQTMAGN": "Magnesium (mg)"
}

value_mapping = {
    "Gender": {1: "Male", 2: "Female"},
    "Race/Ethnicity": {
        1: "Mexican American",
        2: "Other Hispanic",
        3: "Non-Hispanic White",
        4: "Non-Hispanic Black",
        5: "Other Race (Including Multi-Racial)"
    },
    "Education Level": {
        1: "Less than 9th Grade",
        2: "9-11th Grade (Includes 12th Grade with No Diploma)",
        3: "High School Graduate, GED or Equivalent",
        4: "Some College or AA Degree",
        5: "College Graduate or Above",
        6: np.nan,  # Refused
        7: np.nan  # Don't Know
    },
    "Supplement Intake": {
        1: "Yes",
        2: "No",
        7: np.nan,  # Refused
        9: np.nan   # Don't Know
    }
}

# define age bins and labels for categorization
age_bins = [-1, 0, 9, 19, 24, 59, float('inf')]
age_labels = [
    'Infants (< 1 year)',
    'Children (1-9 years)',
    'Adolescents (10-19 years)',
    'Young Adults (20-24 years)',
    'Adults (25-59 years)',
    'Older Adults (60+ years)'
]
