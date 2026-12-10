"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module conducts statistical hypothesis testing to investigate
differences in supplement intake across demographic groups and
survey periods.

The module includes:
- RQ1: Chi-square tests to examine associations between demographic
  characteristics and supplement intake prevalence.
- RQ2: Nonparametric tests (Mann-Whitney U and Kruskal-Wallis tests)
  to compare supplement intake across demographic groups.
- RQ3: Chi-square and Mann-Whitney U tests to compare
  supplement intake prevalence and nutrient intake between
  the 2017-2020 and 2021-2023 survey periods within
  demographic groups.
"""

import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu, kruskal

import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_analysis import rq1_analysis


# helper functions
def _chi_square_test(contingency_table: pd.DataFrame) -> dict | None:
    """
    Perform a chi-square test and summarize the results.

    Args:
    - contingency_table: a non-empty DataFrame of observed frequencies,
      with no rows or columns containing only zeros.

    Returns:
    - A dictionary containing test statistic, p-value, degrees of freedom,
      and expected frequencies.
    - None if the contingency table is invalid.
    """
    condition1 = (contingency_table.sum(axis=1) == 0).any()
    condition2 = (contingency_table.sum(axis=0) == 0).any()
    condition3 = len(contingency_table) < 2

    if condition1 or condition2 or condition3:
        return None

    chi2, p, dof, expected = chi2_contingency(contingency_table)

    return {"Test Statistic": chi2,
            "Degrees of Freedom": dof,
            "P-Value": p,
            "Min Expected Frequency": expected.min(),
            "Expected Frequencies >= 5 (%)": ((expected >= 5).mean() * 100)}


def _bonferroni_correction(df_result: pd.DataFrame,
                           n_tests: int) -> pd.DataFrame:
    """
    Apply a Bonferroni correction and identify significant results.

    Args:
    - df_result: a DataFrame containing statistical test results.
    - n_tests: a positive integer representing the number of tests performed.

    Returns:
    - A DataFrame with adjusted alpha and significance columns appended.
    """
    if not df_result.empty and n_tests > 0:
        adjusted_alpha = 0.05 / n_tests
        df_result["Adjusted Alpha"] = adjusted_alpha
        df_result["Significance"] = (df_result["P-Value"] < adjusted_alpha)

    return df_result


# rq1-3 statistical testing functions
def rq1_chi_square_test(df_rq1: pd.DataFrame,
                        demographics: list[str]) -> pd.DataFrame:
    """
    Perform chi-square tests to examine the association between
    demographic characteristics and supplement intake prevalence.
    Apply a Bonferroni correction to account for multiple tests.

    Args:
    - df_rq1: a DataFrame containing supplement intake prevalence
      counts with columns "Demographics", "Group", "Yes Responses",
      "No Responses".
    - demographics: a list of demographic characteristics to test.

    Returns:
    - A DataFrame containing chi-square statistics, p-values,
      expected-frequency diagnostics, and significance results.
    """

    result = []

    for demo in demographics:
        mask = df_rq1["Demographics"] == demo
        contingency_table = df_rq1[mask].set_index("Group")[
            ["Yes Responses", "No Responses"]
            ]

        condition1 = (contingency_table.sum(axis=1) == 0).any()
        condition2 = (contingency_table.sum(axis=0) == 0).any()
        condition3 = len(contingency_table) < 2

        if condition1 or condition2 or condition3:
            continue

        test_result = _chi_square_test(contingency_table)

        if test_result is None:
            continue

        result.append({
            "Demographic": demo,
            **test_result
        })

    df_result = pd.DataFrame(result)
    df_result = _bonferroni_correction(df_result, n_tests=len(df_result))

    return df_result


def rq2_nonparametric_tests(df: pd.DataFrame,
                            demographics: list[str],
                            supplements: list[str]) -> pd.DataFrame:
    """
    Compare supplement intake across demographic groups using
    nonparametric statistical tests.

    Use the Mann-Whitney U test when a demographic characteristic
    has two groups and the Kruskal-Wallis test when it has three
    or more groups.

    Apply a Bonferroni correction to account for multiple
    comparisons across demographic characteristics and supplements.

    Args:
    - df: a DataFrame containing demographic characteristics and
      supplement intake values.
    - demographics: a list of demographic characteristics to test.
    - supplements: a list of supplement intake variables to analyze.

    Returns:
    - a DataFrame containing test statistics, p-values, sample sizes,
      and significance.
    """
    result = []

    for supp in supplements:
        for demo in demographics:

            # select relevant demo and supp columns,
            # remove missing values as in analysis
            subset = df[[demo, supp]].dropna()

            # extract nutrient intake values for each demographic group
            groups = [
                group[supp].values
                for _, group in subset.groupby(demo)
            ]

            # select the appropriate statistical test
            if len(groups) == 2:
                stat, p = mannwhitneyu(groups[0], groups[1],
                                       alternative="two-sided")
                test_name = "Mann-Whitney U Test"

            elif len(groups) > 2:
                if len(set(value for group in groups for value in group)) == 1:
                    continue

                stat, p = kruskal(*groups)
                test_name = "Kruskal-Wallis Test"

            else:
                continue

            result.append({
                "Supplement": supp,
                "Demographic": demo,
                "Statistical Test": test_name,
                "Test Statistic": stat,
                "P-Value": p,
                "N Groups": len(groups)
            })

    df_result = pd.DataFrame(result)
    df_result = _bonferroni_correction(df_result, n_tests=len(df_result))

    return df_result


def rq3_chi_square_test(df_2023: pd.DataFrame,
                        df_2020: pd.DataFrame,
                        column: str) -> pd.DataFrame:
    """
    Compare supplement use prevalence between the 2017-2020
    and 2021-2023 survey periods within each demographic
    group using chi-square tests.

    Args:
    - df_2023: a DataFrame containing 2021-2023 survey data.
    - df_2020: a DataFrame containing 2017-2020 survey data.
    - column: the demographic characteristic used to stratify
      the comparisons.

    Returns:
    - A DataFrame containing chi-square test results.
    """
    result = []
    groups = pd.concat([df_2023[column], df_2020[column]]).dropna().unique()

    for group in groups:
        subset_2023 = df_2023.loc[df_2023[column] == group,
                                  "Supplement Intake"].dropna()
        subset_2020 = df_2020.loc[df_2020[column] == group,
                                  "Supplement Intake"].dropna()

        contingency_table = pd.DataFrame({
            "Yes Responses": [
                (subset_2020 == 1).sum(),
                (subset_2023 == 1).sum()   
            ],
            "No Responses": [
                (subset_2020 == 0).sum(),
                (subset_2023 == 0).sum()
            ]
        }, index=["2017-2020", "2021-2023"])

        test_result = _chi_square_test(contingency_table)

        if test_result is None:
            continue

        result.append({"Group": group, **test_result})

    df_result = pd.DataFrame(result)
    df_result = _bonferroni_correction(df_result, n_tests=len(df_result))

    return df_result


def rq3_nonparametric_test(df_2023: pd.DataFrame,
                           df_2020: pd.DataFrame,
                           column: str,
                           supplements: list[str]) -> pd.DataFrame:
    """
    Compare supplement intake between two survey periods within
    each demographic group using Mann-Whitney U tests.

    Apply a Bonferroni correction to account for multiple
    comparisons across demographic groups and supplements.

    Args:
    - df_2023: a DataFrame containing demographic and supplement
      intake data from the 2021-2023 survey period.
    - df_2020: a DataFrame containing demographic and supplement
      intake data from the 2017-2020 survey period.
    - column: the demographic characteristic used to stratify
      the comparisons.
    - supplements: a list of supplement intake variables to analyze.

    Returns:
    - a DataFrame containing Mann-Whitney U statistics, p-values,
      sample sizes, descriptive means, and significance results.
    """
    result = []
    groups = pd.concat([df_2023[column], df_2020[column]]).dropna().unique()

    for supp in supplements:
        for group in groups:
            subset_2020 = df_2020.loc[df_2020[column] == group, supp].dropna()
            subset_2023 = df_2023.loc[df_2023[column] == group, supp].dropna()

            # check if both survey periods have observations
            if len(subset_2020) == 0 or len(subset_2023) == 0:
                continue

            # statistical testing
            stat, p = mannwhitneyu(subset_2020, subset_2023,
                                   alternative="two-sided")

            result.append({
                "Supplement": supp,
                "Group": group,
                "Statistical Test": "Mann-Whitney U Test",
                "2017-2020 Sample N": len(subset_2020),
                "2021-2023 Sample N": len(subset_2023),
                "2017-2020 Mean": subset_2020.mean(),
                "2021-2023 Mean": subset_2023.mean(),
                "Mean Difference": subset_2023.mean() - subset_2020.mean(),
                "Test Statistic": stat,
                "P-Value": p
                })

    df_result = pd.DataFrame(result)
    df_result = _bonferroni_correction(df_result, n_tests=len(df_result))

    return df_result


def main() -> None:
    """
    Prepare survey data for both periods, conduct descriptive
    analysis for RQ1, and perform statistical hypothesis testing
    for RQ1, RQ2, and RQ3.
    """
    # load and prepare data for both survey periods
    df_2023 = prepare_data(cfg.DEMO_2021_2023, cfg.SUPL_2021_2023)
    df_2020 = prepare_data(cfg.DEMO_2017_2020, cfg.SUPL_2017_2020)

    # conduct rq1 chi-square tests
    df_rq1 = rq1_analysis(df_2023, cfg.DEMOGRAPHICS)
    rq1_stats = rq1_chi_square_test(df_rq1, cfg.DEMOGRAPHICS)

    # conduct rq2 nonparametric tests
    rq2_stats = rq2_nonparametric_tests(df_2023,
                                        cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS)

    # conduct rq3 chi square & nonparametric tests
    rq3_stats1 = rq3_chi_square_test(df_2023, df_2020, "Age")
    rq3_stats2 = rq3_nonparametric_test(df_2023, df_2020, "Age",
                                        cfg.SUPPLEMENTS)

    # save statistical testing results into csv files
    rq1_stats.to_csv("rq1_chi_square_results.csv", index=False)
    rq2_stats.to_csv("rq2_nonparametric_results.csv", index=False)
    rq3_stats1.to_csv("rq3_chi_square_results.csv", index=False)
    rq3_stats2.to_csv("rq3_nonparametric_results.csv", index=False)


if __name__ == "__main__":
    main()
