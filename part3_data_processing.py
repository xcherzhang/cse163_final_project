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


def _load_data(demo_file: str, supl_file: str) -> pd.DataFrame:
    """
    Load demographic and supplement data from SAS files and merge them
    on the respondent identifier "SEQN" column. Return the merged DataFrame.
    """
    demo_df = pd.read_sas(demo_file)
    supp_df = pd.read_sas(supl_file)

    return pd.merge(demo_df, supp_df, on="SEQN", how="inner")


def _filter_data(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    """
    Filter the merged DataFrame to keep only the columns of interest
    for demographic and supplement data. Return the filtered DataFrame.
    """
    return df[columns].copy()


def _replace_column_names(df: pd.DataFrame,
                          column_mapping: dict[str, str]) -> pd.DataFrame:
    """
    Replace the column names in the DataFrame based on the provided
    mapping dictionary. Return the DataFrame with updated column names.
    """
    return df.rename(columns=column_mapping)


def _replace_column_values(df: pd.DataFrame,
                           column: str,
                           value_mapping: dict[str,
                                               dict[int, str | int | float]]
                           ) -> pd.DataFrame:
    """
    Replace the values in a specific column of the DataFrame based on
    the provided mapping dictionary. Return the DataFrame with updated
    column values.
    """
    df = df.copy()
    df[column] = df[column].replace(value_mapping)

    return df


def _categorize_age(df: pd.DataFrame,
                    age_bins: list[int | float],
                    age_labels: list[str]) -> pd.DataFrame:
    """
    Categorize the age values in the specified column of the DataFrame
    into defined age groups based on the provided bins and labels.
    Return the DataFrame with a new column for age categories.
    """
    df = df.copy()
    df["Age"] = pd.cut(
        df["Age (Not Categorized)"],
        bins=age_bins,
        labels=age_labels,
        right=False
        )

    return df


def prepare_data(demo_file: str, supl_file: str) -> pd.DataFrame:
    """
    Prepare demographic and supplement survey data for analysis.

    Load and merge the two datasets, retain relevant columns,
    standardize column names, recode categorical values, and
    categorize respondents by age.

    Args:
    - demo_file: a path to the demographic SAS dataset.
    - supl_file: ath to the supplement SAS dataset.

    Returns:
    - A cleaned DataFrame containing demographic and supplement
      intake information.
    """
    df = _load_data(demo_file, supl_file)
    df = _filter_data(df, list(cfg.COLUMN_MAPPING.keys()))
    df = _replace_column_names(df, cfg.COLUMN_MAPPING)

    for column, mapping in cfg.VALUE_MAPPING.items():
        df = _replace_column_values(df, column, mapping)

    df = _categorize_age(df, cfg.AGE_BINS, cfg.AGE_LABELS)

    return df
