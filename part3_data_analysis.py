"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

This module contains functions for analysis and visualization of
the NHANES survey data. It includes functions to calculate prevalence
and mean supplement intake by demographics, as well as differences
between survey periods. The results are visualized using bar plots
and box plots, with options to include or exclude outliers.
"""

# import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap

sns.set_theme(style="whitegrid")


def wrap_labels(ax: plt.Axes, width: int | float) -> None:
    """
    Wrap the x-axis labels of a given axis to a specified width,
    starting a new line after each space.
    """
    labels = []
    for label in ax.get_xticklabels():
        text = label.get_text().replace(" (", "\n(")
        wrapped = "\n".join(textwrap.fill(part, width)
                            for part in text.split("\n"))
        labels.append(wrapped)

    ax.set_xticks(ax.get_xticks(), labels, rotation=0, ha='center')


def rq1_analysis(df: pd.DataFrame, demographics: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing demographic and supplement intake
    information, a list of demographic columns of interest, calculate
    the prevalence of supplement intake by demographics, and return
    a DataFrame containing the results.
    """
    # create new df recording prevalence of supplement intake by demographics
    result = []
    rename_columns = {"sum": "Yes Responses",
                      "count": "Total Responses"}

    # find prevalence of supplement intake by demographics
    for demo in demographics:
        grouped = df.groupby(demo)["Supplement Intake"].agg(["sum", "count"])
        grouped["Prevalence"] = grouped["sum"] / grouped["count"] * 100
        grouped = grouped.reset_index().rename(columns={demo: "Group",
                                                        **rename_columns})
        grouped["Demographics"] = demo
        result.append(grouped)

    # reorder the columns for better readability
    df_rq1 = pd.concat(result, ignore_index=True)
    df_rq1["No Responses"] = df_rq1["Total Responses"] - df_rq1["Yes Responses"]
    df_rq1 = df_rq1[["Demographics", "Group", "Yes Responses",
                     "No Responses", "Total Responses", "Prevalence"]]

    return df_rq1


def rq1_visualization(df_rq1: pd.DataFrame, demographics: list[str],
                      year: str) -> None:
    """
    Take in a DataFrame containing demographic and supplement intake
    information and survey year, a list of demographic columns of
    interest, and a survey year. Visualize the prevalence of supplement
    intake by demographics in bar plots.
    """
    # set up the figure and axes for the bar plots
    fig, axs = plt.subplots(nrows=1, ncols=len(demographics), figsize=(30, 4))

    # visualize the prevalence of supplement intake by demographics
    for i, demo in enumerate(demographics):

        demo_mask = df_rq1["Demographics"] == demo

        sns.barplot(data=df_rq1[demo_mask], x="Group", y="Prevalence",
                    ax=axs[i], width=0.5,
                    hue="Group", legend=False, palette="colorblind")

        axs[i].set_ylim(0, 100)
        axs[i].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[i].set_ylabel("Supplement Intake Prevalence (%)")
        axs[i].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[i].containers:
            axs[i].bar_label(container, fmt="%.1f", padding=3)

        # wrap the x-axis labels to avoid overlap
        wrap_labels(axs[i], 15)

        # adjust the layout to prevent overlap
        plt.tight_layout()

    plt.savefig(f"rq1_{year}_prevalence_by_demographics.png")
    plt.close(fig)


def rq2_analysis(df: pd.DataFrame, demographics: list[str],
                 supplements: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing demographic and supplement intake
    information, a list of demographic columns of interest, and a list
    of supplement columns of interest. Calculate the statistics of
    vitamin C, vitamin D, calcium, and magnesium intake by demographic
    groups, and return a DataFrame containing the results.
    """
    # create new df recording statistics of
    #  vitamin C, vitamin D, calcium, and magnesium intake by demographics
    result = []

    rename_columns = {
        "count": "Total Responses",
        "mean": "Mean Intake",
        "std": "Standard Deviation",
        "min": "Minimum Intake",
        "25%": "25th Percentile",
        "50%": "Median Intake",
        "75%": "75th Percentile",
        "max": "Maximum Intake"
    }

    for demo in demographics:
        for supp in supplements:
            grouped = df.groupby(demo)[supp].describe()
            grouped = grouped.reset_index().rename(columns={demo: "Group",
                                                            **rename_columns})
            grouped["Demographics"] = demo
            grouped["Supplement"] = supp
            result.append(grouped)

    # reorder the columns for better readability
    df_rq2 = pd.concat(result, ignore_index=True)
    df_rq2 = df_rq2[["Supplement", "Demographics"] +
                    [col for col in df_rq2.columns
                     if col not in ["Supplement", "Demographics"]]]

    return df_rq2


def rq2_visualization(df: pd.DataFrame, demographics: list[str],
                      supplements: list[str], year: str,
                      outlier: bool = False) -> None:
    """
    Take in a DataFrame containing demographic and supplement
    intake information, a list of demographic columns of interest,
    a list of supplement columns of interest, a True or False value
    indicating whether to include outliers in the box plots, and a
    survey year. Visualize the intake of vitamin C, vitamin D,
    calcium, and magnesium by demographic groups using box plots.
    """
    # visualize the distribution and statistics of
    # vitamin C, vitamin D, calcium, and magnesium intake
    for supp in supplements:

        # set up the figure and axes for each supplement
        fig, axs = plt.subplots(nrows=1, ncols=len(demographics),
                                figsize=(30, 4))

        for i, demo in enumerate(demographics):

            sns.boxplot(data=df, x=demo, y=supp, ax=axs[i],
                        hue=demo, palette="colorblind", legend=False,
                        width=0.5, showfliers=outlier)

            sns.pointplot(data=df, x=demo, y=supp, ax=axs[i],
                          color="black", marker="D", errorbar=("ci", 95),
                          linestyle="none", legend=False)

            axs[i].set_title(f"Intake of {supp} by {demo}")
            axs[i].set_ylabel(f"{supp}")
            axs[i].set(xlabel=None)

            # wrap the x-axis labels to avoid overlap
            wrap_labels(axs[i], 15)

        plt.tight_layout()
        plt.savefig(
            f"rq2_{year}_{supp.lower()}"
            f"_{'with_outliers' if outlier else 'without_outliers'}.png"
            )
        plt.close(fig)


def rq3_analysis(survey_data: dict[str, pd.DataFrame], demo: str,
                 supplements: list[str]) -> pd.DataFrame:
    """
    Take in a dictionary containing survey data for 2017-2020 and 2021-2023,
    a demographic column of interest, and a list of supplement columns of
    interest. Calculate the prevalence of supplement intake and mean
    supplement intake by group for each survey year, and return a DataFrame
    containing the results.
    """
    result = []

    for year, df in survey_data.items():

        # calculate supplement prevalence
        df_prevalence = rq1_analysis(df, [demo])

        # calculate mean supplement intake by group
        df_mean = df.groupby(demo)[supplements].mean().reset_index()
        df_mean = df_mean.rename(columns={
            demo: "Group",
            **{supp: f"Mean {supp}" for supp in supplements}
        })

        # merge prevalence and mean intake
        df_result = pd.merge(
            df_prevalence[["Group", "Prevalence"]],
            df_mean,
            on="Group",
            how="outer"
        )

        # add year column to the result
        df_result["Survey Year"] = year

        # store the one survey result in the list
        result.append(df_result)

    # merge results from both survey periods
    df_rq3 = pd.concat(result, ignore_index=True)

    return df_rq3


def rq3_difference(df_rq3: pd.DataFrame,
                   supplements: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing the results of RQ3 analysis,
    a demographic column of interest, and a list of supplement columns
    of interest. Calculate the prevalence differences and mean intake
    differences by group for each supplement, and return a DataFrame
    containing the results.
    """
    results = []

    for group in df_rq3["Group"].unique():
        group_data = df_rq3[df_rq3["Group"] == group]

        # identify the two survey years
        mask_2023 = group_data["Survey Year"] == "2021-2023"
        mask_2020 = group_data["Survey Year"] == "2017-2020"

        # calculate prevalence difference
        prevalence_diff = (
            group_data.loc[mask_2023, "Prevalence"].iloc[0]
            - group_data.loc[mask_2020, "Prevalence"].iloc[0]
        )

        # create a dictionary for the current group
        new_row = {
            "Group": group,
            "Prevalence Difference": prevalence_diff
        }

        # calculate mean intake differences
        for supp in supplements:
            mean_diff = (
                group_data.loc[mask_2023, f"Mean {supp}"].iloc[0]
                - group_data.loc[mask_2020, f"Mean {supp}"].iloc[0]
            )

            new_row[f"Mean {supp} Difference"] = mean_diff

        # store the completed row
        results.append(new_row)

    return pd.DataFrame(results)


def rq3_visualization(df_rq3: pd.DataFrame, demo: str,
                      supplements: list[str]) -> None:
    """
    Take in a DataFrame containing the results of RQ3 analysis,
    a demographic column of interest, and a list of supplement
    columns of interest. Visualize the difference in prevalence
    and mean intake for each supplement between survey periods
    in paired bar plots.
    """
    # set up the figure and axes for the bar plots
    fig, axs = plt.subplots(nrows=1, ncols=(len(supplements) + 1),
                            figsize=(40, 6))

    sns.barplot(data=df_rq3, x="Group", y="Prevalence",
                ax=axs[0], hue="Survey Year", legend=True,
                palette="colorblind")

    sns.move_legend(axs[0], "upper center")

    axs[0].set_ylim(0, 100)
    axs[0].set_title(f"Prevalence of Supplement Intake by {demo}")
    axs[0].set_ylabel("Supplement Intake Prevalence (%)")
    axs[0].set(xlabel=None)

    # add bar labels to the bars
    for container in axs[0].containers:
        axs[0].bar_label(container, fmt="%.1f", padding=3)

    # wrap the x-axis labels to avoid overlap
    wrap_labels(axs[0], 15)

    for i, supp in enumerate(supplements):

        sns.barplot(data=df_rq3, x="Group", y=f"Mean {supp}",
                    ax=axs[i + 1], hue="Survey Year",
                    legend=True, palette="colorblind")

        sns.move_legend(axs[i + 1], "upper center")

        axs[i + 1].set_title(f"Mean Intake of {supp} by {demo}")
        axs[i + 1].set_ylabel(f"{supp}")
        axs[i + 1].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[i + 1].containers:
            axs[i + 1].bar_label(container, fmt="%.1f", padding=3)

        # wrap the x-axis labels to avoid overlap
        wrap_labels(axs[i + 1], 15)

    plt.tight_layout()
    plt.savefig("rq3_survey_period_difference.png")
    plt.close(fig)


def rq3_sample_size(survey_data: dict[str, pd.DataFrame], demo: str,
                    supplements: list[str]) -> pd.DataFrame:
    """
    Take in a dictionary containing survey data for 2017-2020 and 2021-2023,
    a demographic column of interest, and a list of supplement columns of
    interest. Calculate the sample size (number of responses) for each
    demographic group and supplement, and return a DataFrame containing
    the results.
    """
    result = []

    for year, df in survey_data.items():

        # calculate supplement prevalence
        df_prevalence = rq1_analysis(df, [demo])

        # calculate mean supplement intake by group
        df_mean = df.groupby(demo)[supplements].count().reset_index()
        df_mean = df_mean.rename(columns={
            demo: "Group",
            **{supp: f"# Responses to {supp}" for supp in supplements}
        })

        # merge prevalence and mean intake
        df_result = pd.merge(
            df_prevalence[["Group", "Total Responses"]],
            df_mean,
            on="Group",
            how="outer"
        )

        # add year column to the result
        df_result["Survey Year"] = year

        # store the one survey result in the list
        result.append(df_result)

    # merge results from both survey periods
    df_sample_size = pd.concat(result, ignore_index=True)
    df_sample_size = df_sample_size.rename(columns={
        "Total Responses": "# Responses to Supplement Intake"
        })

    return df_sample_size
