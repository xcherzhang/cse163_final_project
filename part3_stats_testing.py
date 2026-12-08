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
- RQ3: Mann-Whitney U tests to compare supplement intake between
  the 2017-2020 and 2021-2023 survey periods within demographic groups.

Statistical results are saved as separate CSV files for each
research question.
"""

import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_analysis import rq1_analysis

import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu, kruskal


def rq1_chi_square_test(df_rq1: pd.DataFrame, demographics: list) -> None:
    """
    Perform chi-square tests to examine the association between
    demographic characteristics and supplement intake prevalence.
    Apply a Bonferroni correction to account for multiple tests.

    Args:
    - df_rq1: a DataFrame containing supplement intake prevalence
      counts with columns "Demographics", "Group", "Yes Responses",
      "No Responses".
    - demographics: a list of demographic characteristics to test.

    Saves:
    - rq1_stats_results.csv: a csv file including Chi-square statistics,
      p-values, expected frequencies, and significance results.
    """

    result = []

    # filter selected demographics
    for demo in demographics:
        mask = df_rq1["Demographics"] == demo
        subset = df_rq1[mask].copy()

        # construct contingency table
        contingency_table = subset.set_index("Group")[
            ["Yes Responses", "No Responses"]
            ]

        # perform chi-square test
        chi2, p, dof, expected = chi2_contingency(contingency_table)

        # check expected frequencies
        min_expected = expected.min()
        cells_ge_5 = (expected >= 5).mean() * 100

        result.append({
            "Demographics": demo,
            "Chi-Square Statistic": chi2,
            "Degrees of Freedom": dof,
            "P-Value": p,
            "Min Expected Frequency": min_expected,
            "Expected Frequencies >= 5 (%)": cells_ge_5
        })

    df_result = pd.DataFrame(result)

    # bonferroni correction
    if not df_result.empty:
        df_result["Adjusted Alpha"] = 0.05 / len(demographics)
        df_result["Significance"] = (
            df_result["P-Value"] < df_result["Adjusted Alpha"]
        )

    # save the result to a csv file
    df_result.to_csv("rq1_stats_results.csv", index=False)


def rq2_nonparametric_tests(df: pd.DataFrame, demographics: list,
                            supplements: list) -> None:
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

    Saves:
    - rq2_stats_results.csv: test statistics, p-values, sample sizes,
      and significance.
    """
    result = []

    # examine one supplement and one demographic characteristic at a time
    for supp in supplements:
        for demo in demographics:

            # select relevant demo and supp columns,
            # remove missing values as analysis
            subset = df[[demo, supp]].dropna()

            # extract nutrient intake values for each demographic group
            groups = [
                group[supp].values
                for _, group in subset.groupby(demo)
            ]

            # select the appopriate statstical test
            if len(groups) == 2:
                stat, p = mannwhitneyu(groups[0], groups[1],
                                       alternative="two-sided")
                test_name = "Mann-Whitney U Test"

            elif len(groups) > 2:
                stat, p = kruskal(*groups)
                test_name = "Kruskal-Wallis Test"

            else:
                continue

            result.append({
                "Supplement": supp,
                "Demographic": demo,
                "Statistical Test": test_name,
                "Statistic": stat,
                "P-Value": p,
                "N Groups": len(groups),
                "Group Sample Sizes": [len(g) for g in groups]
            })

    df_result = pd.DataFrame(result)

    # bonferroni correction
    if not df_result.empty:
        df_result["Adjusted Alpha"] = (
            0.05 / (len(demographics) * len(supplements))
        )
        df_result["Significance"] = (
            df_result["P-Value"] < df_result["Adjusted Alpha"]
        )

    # save the result to a csv file
    df_result.to_csv("rq2_stats_results.csv", index=False)


def rq3_nonparametric_tests(df_2023: pd.DataFrame, df_2020: pd.DataFrame,
                            column: str, supplements: list[str]) -> None:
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

    Saves:
    - rq3_stats_results.csv: Mann-Whitney U statistics, p-values,
      sample sizes, descriptive means, and significance results.
    """
    result = []
    groups = df_2023[column].dropna().unique()

    # examine one supplement at a time
    for supp in supplements:
        for group in groups:
            subset_2023 = df_2023.loc[df_2023[column] == group, supp].dropna()
            subset_2020 = df_2020.loc[df_2020[column] == group, supp].dropna()

            # check if both survey periods have observations
            if len(subset_2023) == 0 or len(subset_2020) == 0:
                continue

            # statistical testing
            stat, p = mannwhitneyu(subset_2020, subset_2023,
                                   alternative="two-sided")

            result.append({
                "Nutrient": supp,
                "Group": group,
                "Statistical Test": "Mann-Whitney U Test",
                "2017-2020 Sample N": len(subset_2020),
                "2021-2023 Sample N": len(subset_2023),
                "2017-2020 Mean": subset_2020.mean(),
                "2021-2023 Mean": subset_2023.mean(),
                "Mean Difference": subset_2023.mean() - subset_2020.mean(),
                "Statistic": stat,
                "P-Value": p
                })

    df_result = pd.DataFrame(result)

    # bonferroni correction
    if not df_result.empty:
        df_result["Adjusted Alpha"] = (
            0.05 / (len(groups) * len(supplements))
        )
        df_result["Significance"] = (
            df_result["P-Value"] < df_result["Adjusted Alpha"]
        )

    # save the result to a csv file
    df_result.to_csv("rq3_stats_results.csv", index=False)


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
    rq1_chi_square_test(df_rq1, cfg.DEMOGRAPHICS)

    # conduct rq2 nonparametric tests
    rq2_nonparametric_tests(df_2023, cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS)

    # conduct rq3 nonparametric tests
    rq3_nonparametric_tests(df_2023, df_2020, "Age", cfg.SUPPLEMENTS)


if __name__ == "__main__":
    main()
