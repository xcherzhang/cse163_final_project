"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

"""
import part3_configuration as cfg
from part3_data_processing import prepare_data
from part3_data_analysis import rq1_analysis

import pandas as pd
from scipy.stats import chi2_contingency, mannwhitneyu, kruskal
# from statsmodels.stats.multitest import multipletests


def rq1_chi_square_test(df_rq1: pd.DataFrame, demographics: list) -> pd.DataFrame:
    """
    Takes in a DataFrame containing RQ1 prevalence analysis results,
    a list of demographics of interest. Perform chi-square tests for
    the prevalence of supplement intake across different demographic groups.
    Return a DataFrame with demographic groups and their chi-square statistics.
    """
    result = []

    # filter selected demographics
    for demo in demographics:
        mask = df_rq1["Demographics"] == demo
        subset = df_rq1[mask].copy()

        # construct contingency table
        contingency_table = subset[["Yes Responses", "No Responses"]].set_axis(subset["Group"])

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
    df_result["Adjusted Alpha"] = 0.05 / len(demographics)
    df_result["Significance"] = df_result["P-Value"] < df_result["Adjusted Alpha"]

    return df_result


def rq2_nonparametric_tests(df: pd.DataFrame, demographics: list, supplements: list) -> pd.DataFrame:
    """
    Compare supplement intake across demographic categories using
    Mann-Whitney U (2 groups) or Kruskal-Wallis (3+ groups).
    """
    result = []

    for supp in supplements:
        for demo in demographics:

            # select relevant demo and supp columns, remove missing values as analysis
            subset = df[[demo, supp]].dropna()

            # extract nutrient intake values for each demographic group
            groups = [
                group[supp].values
                for name, group in subset.groupby(demo)
            ]

            # select the appopriate statstical test
            if len(groups) == 2:
                stat, p = mannwhitneyu(groups[0], groups[1], alternative="two-sided")
                test_name = "Mann-Whitney U Test"
    
            elif len(groups) > 2:
                stat, p = kruskal(*groups)
                test_name = "Krukall-Wallis Test"

            else:
                continue

            result.append({
                "Supplement": supp,
                "Demographic": demo,
                "Statistical Test": test_name,
                "Statistic": stat,
                "P-Value": p,
                "# Groups": len(groups),
                "Sample Size": len(subset)
            })

    df_result = pd.DataFrame(result)
    df_result["Adjusted Alpha"] = 0.05 / (len(demographics) * len(supplements))
    df_result["Significance"] = df_result["P-Value"] < df_result["Adjusted Alpha"]

    return df_result


def rq3_nonparametric_tests(df_2023: pd.DataFrame, df_2020: pd.DataFrame,
                           column: str, supplements: list[str]) -> pd.DataFrame:
    """
    Placeholder for rq3 tests.
    """
    result = []

    for supp in supplements:
        for group in df_2023[column].unique():
            subset_2023 = df_2023[[column, supp]].dropna()
            subset_2020 = df_2020[[column, supp]].dropna()

            # check if both survey periods have observations
            if len(subset_2023) == 0 or len(subset_2020) == 0:
                continue

            # statistical testing
            stat, p = mannwhitneyu(subset_2020, subset_2023, alternative="two-sided")

            result.append({"Nutrient": supp,
                           "Group": group,
                           "Statistical Test": "Mann-Whitney U Test",
                           "# 2017-2020 Sample": len(subset_2020),
                           "# 2021-2023 Sample": len(subset_2023),
                           "2017-2020 Mean": subset_2020.mean(),
                           "2021-2023 Mean": subset_2023.mean(),
                           "Mean Difference": subset_2023.mean() - subset_2020.mean(),
                           "Statistic": stat,
                           "P-Value": p
                           })
    
    df_result = pd.DataFrame(result)
    df_result["Adjusted Alpha"] = 0.05 / (df_2023[column].nunique() * len(supplements))
    df_result["Significance"] = df_result["P-Value"] < df_result["Adjusted Alpha"]

    return df_result


def main():
    # load and prepare data for both survey periods
    df_2023 = prepare_data(cfg.DEMO2023, cfg.SUPL2023)
    df_2020 = prepare_data(cfg.DEMO2020, cfg.SUPL2020)

    # rq1 chi-square test
    df_rq1 = rq1_analysis(df_2023, cfg.demographics)
    chi_square_results = rq1_chi_square_test(df_rq1, cfg.demographics)
    chi_square_results.to_csv("rq1_stats_results.csv", index=False)

    # rq2 nonparametric tests
    rq2_test = rq2_nonparametric_tests(df_2023, cfg.demographics, cfg.supplements)
    rq2_test.to_csv("rq2_stats_results.csv", index=False)

    # rq3 nonparametric tests
    rq3_test = rq3_nonparametric_tests(df_2023, df_2020, "Age", cfg.supplements)
    rq3_test.to_csv("rq3_stats_results,csv", index=False)


if __name__ == "__main__":
    main()
