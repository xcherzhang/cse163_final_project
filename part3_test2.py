"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module tests the statistical hypothesis testing functions
implemented in part3_statistical_analysis.py.
"""

import pandas as pd
import numpy as np

from part3_stats_testing import (_chi_square_test,
                                 _bonferroni_correction,
                                 rq1_chi_square_test,
                                 rq2_nonparametric_tests,
                                 rq3_chi_square_test,
                                 rq3_nonparametric_test)


# test helper functions
def test_chi_square_test() -> None:
    """
    Test _chi_square_test function.
    """
    # perfectly balanced table with chi2 = 0, p = 1
    df_normal = pd.DataFrame({"Yes Responses": [10, 10],
                              "No Responses": [10, 10]})
    normal = _chi_square_test(df_normal)

    expected_columns = {"Chi-Square Statistic",
                        "Degrees of Freedom",
                        "P-Value",
                        "Min Expected Frequency",
                        "Expected Frequencies >= 5 (%)"}

    assert set(normal.keys()) == expected_columns
    assert np.isclose(normal["Chi-Square Statistic"], 0.0)
    assert np.isclose(normal["Degrees of Freedom"], 1)
    assert np.isclose(normal["P-Value"], 1.0)
    assert np.isclose(normal["Min Expected Frequency"], 10.0)
    assert np.isclose(normal["Expected Frequencies >= 5 (%)"], 100.0)

    # small expected counts with 0% of cells have expected >= 5
    df_small = pd.DataFrame({"Yes Responses": [1, 2],
                             "No Responses": [2, 1]})
    small = _chi_square_test(df_small)

    assert np.isclose(small["Expected Frequencies >= 5 (%)"], 0.0)


def test_bonferroni_correction() -> None:
    """
    Test _bonferroni_correction function.
    """
    df = pd.DataFrame({"P-Value": [0.001, 0.02, 0.04]})
    result = _bonferroni_correction(df, n_tests=3)

    assert np.isclose(result["Adjusted Alpha"], 0.05 / 3).all()
    assert result["Significance"].tolist() == [True, False, False]


def test_rq1_chi_square_test() -> None:
    """
    Test rq1_chi_square_test function.
    """
    df_rq1 = pd.DataFrame({
        "Demographics": ["Gender", "Gender", "Age", "Age", "Age"],
        "Group": ["Male", "Female", "Young", "Mid", "Old"],
        "Yes Responses": [30, 50, 10, 20, 40],
        "No Responses": [70, 50, 90, 80, 60],
    })

    result = rq1_chi_square_test(df_rq1, demographics=["Gender", "Age"])

    gender = result[result["Demographic"] == "Gender"].iloc[0]
    age = result[result["Demographic"] == "Age"].iloc[0]

    assert np.isclose(gender["Chi-Square Statistic"], 7.5208333333)
    assert np.isclose(gender["P-Value"], 0.0060989459)
    assert gender["Degrees of Freedom"] == 1

    assert np.isclose(age["Chi-Square Statistic"], 26.0869565217)
    assert np.isclose(age["P-Value"], 0.00000216416)
    assert age["Degrees of Freedom"] == 2

    assert np.isclose(result["Adjusted Alpha"], 0.025).all()


def test_rq2_nonparametric_tests() -> None:
    """
    Test rq2_nonparametric_tests function.
    """
    df = pd.DataFrame({
        "Gender": ["Male", "Male", "Male", "Female",
                   "Female", "Female", np.nan],
        "Race or Ethnicity": ["Mexican American", "Mexican American",
                              "Other Hispanic", "Other Hispanic",
                              "Non-Hispanic White", "Non-Hispanic White",
                              "Mexican American"],
        "Vitamin D (mg)": [10.0, 12.0, 11.0, 50.0, 52.0, 49.0, 10.5],
        })

    result = rq2_nonparametric_tests(
        df=df,
        demographics=["Gender", "Race or Ethnicity"],
        supplements=["Vitamin D (mg)"]
        )

    assert result["Supplement"].eq("Vitamin D (mg)").all()
    assert result["Demographic"].tolist() == ["Gender", "Race or Ethnicity"]
    assert result["Statistical Test"].tolist() == ["Mann-Whitney U Test",
                                                   "Kruskal-Wallis Test"]

    assert np.isclose(result.loc[0, "Statistic"], 9.0)
    assert np.isclose(result.loc[0, "P-Value"], 0.1)

    assert np.isclose(result.loc[1, "Statistic"], 3.60714)
    assert np.isclose(result.loc[1, "P-Value"], 0.16471)

    assert result["N Groups"].tolist() == [2, 3]

    assert np.isclose(result["Adjusted Alpha"], 0.025).all()
    assert result["Significance"].tolist() == [False, False]


def test_rq3_chi_square_test() -> None:
    """
    Test rq3_chi_square_test function.
    """
    df_2023 = pd.DataFrame({
        "Age": (["Young Adults"] * 10 + ["Adults"] * 10 + ["Infants"] * 5),
        "Supplement Intake": ([1] * 8 + [0] * 2 + [1] * 5 + [0] * 5 + [1] * 5)
        })
    df_2020 = pd.DataFrame({
        "Age": (["Young Adults"] * 10 + ["Adults"] * 10
                + ["Infants"] * 5 + [np.nan]),
        "Supplement Intake": ([1] * 2 + [0] * 8 + [1] * 5
                              + [0] * 5 + [1] * 5 + [1])
        })

    result = rq3_chi_square_test(df_2023, df_2020, column="Age")

    # "Infants" has 0 "No Responses" in both periods and is skipped
    # NaN should be ignored
    assert result["Group"].tolist() == ["Young Adults", "Adults"]
    assert result["Degrees of Freedom"].tolist() == [1, 1]

    assert np.isclose(result.loc[0, "Chi-Square Statistic"], 5.0)
    assert np.isclose(result.loc[0, "P-Value"], 0.0253473)

    assert np.isclose(result.loc[1, "Chi-Square Statistic"], 0.0)
    assert np.isclose(result.loc[1, "P-Value"], 1.0)

    assert np.isclose(result["Adjusted Alpha"], 0.025).all()
    assert result["Significance"].tolist() == [False, False]


def test_rq3_nonparametric_test() -> None:
    """
    Test rq3_nonparmetric_tests function.
    """
    df_2023 = pd.DataFrame({
        "Age": ["Young Adults", "Young Adults", "Young Adults",
                "Adults", "Adults", "Adults", "Infants"],
        "Vitamin D (mg)": [50.0, 52.0, 54.0, 20.0, 21.0, 20.0, 99.0]
        })
    df_2020 = pd.DataFrame({
        "Age": ["Young Adults", "Young Adults", "Young Adults",
                "Adults", "Adults", "Adults", np.nan],
        "Vitamin D (mg)": [10.0, 12.0, 14.0, 20.0, 21.0, 20.0, 15.0]
        })

    result = rq3_nonparametric_test(df_2023=df_2023,
                                    df_2020=df_2020,
                                    column="Age",
                                    supplements=["Vitamin D (mg)"])

    # "Infants" and NaN should be skipped, leaving 2 valid age groups
    assert result["Supplement"].eq("Vitamin D (mg)").all()
    assert result["Group"].tolist() == ["Young Adults", "Adults"]
    assert result["Statistical Test"].tolist() == [
        "Mann-Whitney U Test",
        "Mann-Whitney U Test"
    ]
    assert result["2017-2020 Sample N"].tolist() == [3, 3]
    assert result["2021-2023 Sample N"].tolist() == [3, 3]

    assert np.isclose(result.loc[0, "2017-2020 Mean"], 12.0)
    assert np.isclose(result.loc[0, "2021-2023 Mean"], 52.0)
    assert np.isclose(result.loc[0, "Mean Difference"], 40.0)
    assert np.isclose(result.loc[1, "Mean Difference"], 0.0)

    assert np.isclose(result.loc[0, "Statistic"], 0.0)
    assert np.isclose(result.loc[0, "P-Value"], 0.1)
    assert np.isclose(result.loc[1, "Statistic"], 4.5)
    assert np.isclose(result.loc[1, "P-Value"], 1.0)

    assert np.isclose(result["Adjusted Alpha"], 0.025).all()
    assert result["Significance"].tolist() == [False, False]


def main() -> None:
    test_chi_square_test()
    test_bonferroni_correction()
    test_rq1_chi_square_test()
    test_rq2_nonparametric_tests()
    test_rq3_chi_square_test()
    test_rq3_nonparametric_test()
    print("All tests passed!")


if __name__ == "__main__":
    main()
