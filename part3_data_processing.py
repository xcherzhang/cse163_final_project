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


def filter_data(df: pd.DataFrame, demo_columns: list,
                supl_columns: list) -> pd.DataFrame:
    """
    Filter the merged DataFrame to keep only the columns of interest
    for demographic and supplement data. Return the cleaned DataFrame.
    """
    return df[demo_columns + supl_columns]


def replace_column_names(df: pd.DataFrame,
                         column_mapping: dict) -> pd.DataFrame:
    """
    Replace the column names in the DataFrame based on the provided
    mapping dictionary. Return the DataFrame with updated column names.
    """
    return df.rename(columns=column_mapping)


def replace_column_values(df: pd.DataFrame, column: str,
                          value_mapping: dict) -> pd.DataFrame:
    """
    Replace the values in a specific column of the DataFrame based on
    the provided mapping dictionary. Return the DataFrame with updated
    column values.
    """
    df[column] = df[column].replace(value_mapping)
    return df


def categorize_age(df: pd.DataFrame,
                   age_bins: list, age_labels: list) -> pd.DataFrame:
    """
    Categorize the age values in the specified column of the DataFrame
    into defined age groups based on the provided bins and labels.
    Return the DataFrame with a new column for age categories.
    """
    df["Age Category"] = pd.cut(df["Age"], bins=age_bins,
                                labels=age_labels, right=False)
    return df
