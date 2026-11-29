"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This program creates dataframe by merging demographic and dietary
supplement data from NHANES 2023 and 2020 datasets. It includes
functions to load, merge, and filter the columns of interest
for further data analysis.
"""

import pandas as pd


def load_data(demographics: str, supplements: str) -> pd.DataFrame:
    """
    Load demographic and supplement data from SAS files and merge them
    on the respondent identifier "SEQN" column. Return the merged DataFrame.
    """
    demo_df = pd.read_sas(demographics)
    supp_df = pd.read_sas(supplements)
    return pd.merge(demo_df, supp_df, on="SEQN")


def clean_data(df: pd.DataFrame, demo_columns: list,
               supl_columns: list) -> pd.DataFrame:
    """
    Filter the merged DataFrame to keep only the columns of interest
    for demographic and supplement data. Return the cleaned DataFrame.
    """
    return df[demo_columns + supl_columns]
