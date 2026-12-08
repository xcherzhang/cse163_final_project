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


# helper functions
def chi_square_test(contingency_table: pd.DataFrame) -> dict:
    """
    Perform a chi-square test and summarize the results.

    Args:
    - contingency_table: a DataFrame containing binary responses

    Returns:
    - a dictionary containing test statistic, p-value, degrees of freedom,
    and expected frequencies.
    """
    chi2, p, dof, expected = chi2_contingency(contingency_table)

    return {
        "Chi-Square Statistic": chi2,
        "Degrees of Freedom": dof,
        "P-Value": p,
        "Min Expected Frequency": expected.min(),
        "Expected Frequencies >= 5 (%)": ((expected >= 5).mean() * 100)
        }


def test_significance(df_result: pd.DataFrame, n_tests: int) -> pd.DataFrame:
    """
    Apply a Bonferroni correction (if n_tests > 1)
    and identify significant results.

    Args:
    - df_result: a DataFrame with test statistics.
    - n_tests: a integer number of tests performed together.

    Returns:
    - a DataFrame appending test significance result to
      df_result input.
    """
    if not df_result.empty and n_tests > 0:
        adjusted_alpha = 0.05 / n_tests
        df_result["Adjusted Alpha"] = adjusted_alpha
        df_result["Significance"] = (df_result["P-Value"] < adjusted_alpha)

    return df_result


def save_results(df_result: pd.DataFrame, filename: str) -> None:
    """
    Save statistical test results to a CSV file.

    Args:
    - df_result: a DataFrame with test statistics.
    - filename: a string used to name the output csv file.
    """
    df_result.to_csv(filename, index=False)


# rq1-3 statistical testing
def rq1_chi_square_test(df_rq1: pd.DataFrame,
                        demographics: list) -> pd.DataFrame:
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
    - a DataFrame including Chi-square statistics, p-values,
      expected frequencies, and significance results.
    """

    result = []

    for demo in demographics:
        mask = df_rq1["Demographics"] == demo
        subset = df_rq1[mask].copy()

        contingency_table = subset.set_index("Group")[
            ["Yes Responses", "No Responses"]
            ]

        test_result = chi_square_test(contingency_table)
        result.append({
            "Demographics": demo,
            **test_result
        })

    df_result = pd.DataFrame(result)
    df_result = test_significance(df_result, n_tests=len(demographics))

    return df_result


def rq2_nonparametric_tests(df: pd.DataFrame, demographics: list,
                            supplements: list) -> pd.DataFrame:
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
    df_result = test_significance(df_result, n_tests=len(df_result))

    return df_result


def rq3_chi_square_test(df_2023: pd.DataFrame,
                        df_2020: pd.DataFrame) -> pd.DataFrame:
    """
    Compare overall supplement use prevalence between the
    2017-2020 and 2021-2023 survey periods using a chi-square
    test of independence.

    Args:
    - df_2023: a DataFrame containing 2021-2023 survey data.
    - df_2020: a DataFrame containing 2017-2020 survey data.

    Returns:
    - A DataFrame containing chi-square test results.
    """
    prevalence_2023 = rq1_analysis(df_2023, ["Age"])
    prevalence_2020 = rq1_analysis(df_2020, ["Age"])

    contingency_table = pd.DataFrame({
        "Yes Responses": [
            (prevalence_2023["Yes Responses"].sum()),
            (prevalence_2020["Yes Responses"].sum())
        ],
        "No Responses": [
            (prevalence_2023["No Responses"].sum()),
            (prevalence_2020["No Responses"].sum())
        ]
    }, index=["2021-2023", "2017-2020"])

    test_result = chi_square_test(contingency_table)
    df_result = pd.DataFrame([test_result])
    df_result = test_significance(df_result, n_tests=len(df_result))

    return df_result


def rq3_nonparametric_tests(df_2023: pd.DataFrame,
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
    df_result = test_significance(df_result, n_tests=len(df_result))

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
    save_results(rq1_stats, "rq1_stats_results.csv")

    # conduct rq2 nonparametric tests
    rq2_stats = rq2_nonparametric_tests(df_2023,
                                        cfg.DEMOGRAPHICS, cfg.SUPPLEMENTS)
    save_results(rq2_stats, "rq2_stats_results.csv")

    # conduct rq3 nonparametric tests
    rq3_stats1 = rq3_chi_square_test(df_2023, df_2020)
    save_results(rq3_stats1, "rq3_stats_results1.csv")
    rq3_stats2 = rq3_nonparametric_tests(df_2023, df_2020,
                                         "Age", cfg.SUPPLEMENTS)
    save_results(rq3_stats2, "rq3_stats_results2.csv")


if __name__ == "__main__":
    main()
