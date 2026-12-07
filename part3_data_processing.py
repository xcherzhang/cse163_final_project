"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module contains functions for loading, merging, filtering, renaming,
recoding, and categorizing age in the NHANES survey data. It provides a
pipeline for preparing the data for analysis and visualization in the main
script.
"""

import pandas as pd
import part3_configuration as cfg


def load_data(demo_file: str, supl_file: str) -> pd.DataFrame:
    """
    Load demographic and supplement data from SAS files and merge them
    on the respondent identifier "SEQN" column. Return the merged DataFrame.
    """
    demo_df = pd.read_sas(demo_file)
    supp_df = pd.read_sas(supl_file)
    return pd.merge(demo_df, supp_df, on="SEQN")


def filter_data(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """
    Filter the merged DataFrame to keep only the columns of interest
    for demographic and supplement data. Return the cleaned DataFrame.
    """
    return df[columns]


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
    df["Age"] = pd.cut(df["Age (Not Categorized)"], bins=age_bins,
                                labels=age_labels, right=False)
    return df


def prepare_data(demo_file: str, supl_file: str) -> pd.DataFrame:
    """
    Load, merge, filter, rename, recode, and age-categorize one survey
    period, and return the cleaned DataFrame.
    """
    df = load_data(demo_file, supl_file)
    df = filter_data(df, list(cfg.column_mapping.keys()))
    df = replace_column_names(df, cfg.column_mapping)

    for column, mapping in cfg.value_mapping.items():
        df = replace_column_values(df, column, mapping)

    return categorize_age(df, cfg.age_bins, cfg.age_labels)
