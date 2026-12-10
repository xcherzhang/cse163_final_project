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

import textwrap

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")


def _wrap_labels(ax: plt.Axes, width: int) -> None:
    """
    Wrap the x-axis labels of a given axis to a specified width,
    starting a new line before (parenthesis).

    Args:
    - ax: matplotlib axis whose tick labels will be wrapped.
    - width: maximum character width for each line.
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
    Calculate supplement intake prevalence across demographic groups.

    Args:
    - df: a survey DataFrame containing demographic characteristics and
      supplement intake responses.
    - demographics: a list of demographic characteristics.

    Returns:
    - a DataFrame containing the number of yes/no responses,
      total responses, and supplement intake prevalence for
      each demographic group.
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
    df_rq1["No Responses"] = (
        df_rq1["Total Responses"] - df_rq1["Yes Responses"]
    )
    df_rq1 = df_rq1[["Demographics", "Group", "Yes Responses",
                     "No Responses", "Total Responses", "Prevalence"]]

    return df_rq1


def rq1_visualization(df_rq1: pd.DataFrame,
                      demographics: list[str],
                      filename: str) -> None:
    """
    Visualize the prevalence of supplement intake across demographic groups.

    Args:
    - df_rq1: a DataFrame containing rq1_analysis result.
    - demographics: a list of demographic characteristics.
    - filename: a string represents the name for the png file.

    Saves:
    - a png file containing bar plots visualizing the prevalence
      of supplement intake across demographic groups.
    """
    # set up the figure and axes for the bar plots
    fig, axs = plt.subplots(nrows=1, ncols=len(demographics),
                            figsize=(30, 4), squeeze=False)

    # visualize the prevalence of supplement intake by demographics
    for i, demo in enumerate(demographics):

        demo_mask = df_rq1["Demographics"] == demo

        sns.barplot(data=df_rq1[demo_mask], x="Group", y="Prevalence",
                    ax=axs[0, i], width=0.5,
                    hue="Group", legend=False, palette="colorblind")

        axs[0, i].set_ylim(0, 100)
        axs[0, i].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[0, i].set_ylabel("Supplement Intake Prevalence (%)")
        axs[0, i].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[0, i].containers:
            axs[0, i].bar_label(container, fmt="%.1f", padding=3)

        # wrap the x-axis labels to avoid overlap
        _wrap_labels(axs[0, i], 15)

    # adjust the layout to prevent overlap
    plt.tight_layout()
    plt.savefig(filename)
    plt.close(fig)


def rq2_analysis(df: pd.DataFrame,
                 demographics: list[str],
                 supplements: list[str]) -> pd.DataFrame:
    """
    Calculate descriptive statistics of supplement intake across
    demographic groups.

    Args:
    - df: a survey DataFrame containing demographic
      characteristics and supplement intake values.
    - demographics: a list of demographic characteristics.
    - supplements: a list of supplements of interst.

    Returns:
    - A DataFrame containing sample size, mean, standard deviation,
      minimum, maximum, median, and quartiles for each supplement
      and demographic group.
    """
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

    # calculate descriptive statistics for each demographic group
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


def rq2_visualization(df: pd.DataFrame,
                      demographics: list[str],
                      supplements: list[str],
                      file_prefix: str,
                      show_outliers: bool = False) -> None:
    """
    Visualize supplement intake distributions across demographic groups.

    Args:
    - df: a survey DataFrame.
    - demographics: a list of demographic characteristics.
    - supplements: a list of supplement intake variables.
    - year: the survey period used in the output filenames.
    - file_prefix: a string representing the prefix of output png files.
    - show_outliers: a boolean, True to display outliers in the box plots.

    Saves:
    - png files with box plots for each supplement and demographic
      groups, with mean intake estimate at 95% confidence intervals.
    """
    # visualize the distribution and statistics of
    # vitamin C, vitamin D, calcium, and magnesium intake
    for supp in supplements:

        # set up the figure and axes for each supplement
        fig, axs = plt.subplots(nrows=1, ncols=len(demographics),
                                figsize=(30, 4), squeeze=False)

        for i, demo in enumerate(demographics):

            sns.boxplot(data=df, x=demo, y=supp, ax=axs[0, i],
                        hue=demo, palette="colorblind", legend=False,
                        width=0.5, showfliers=show_outliers)

            sns.pointplot(data=df, x=demo, y=supp, ax=axs[0, i],
                          color="black", marker="D", errorbar=("ci", 95),
                          linestyle="none", legend=False)

            axs[0, i].set_title(f"Supplement-Derived {supp} Intake by {demo}")
            axs[0, i].set_ylabel(f"{supp}")
            axs[0, i].set(xlabel=None)

            # wrap the x-axis labels to avoid overlap
            _wrap_labels(axs[0, i], 15)

        # format supplement variable for file name
        supp_split = supp.lower().split()
        supp_formated = "_".join(supp_split)

        plt.tight_layout()
        plt.savefig(
            f"{file_prefix}_{supp_formated}"
            f"_{'with_outliers' if show_outliers else 'without_outliers'}.png"
            )
        plt.close(fig)


def rq3_analysis(survey_data: dict[str, pd.DataFrame],
                 demo: str, supplements: list[str]) -> pd.DataFrame:
    """
    Calculate supplement intake prevalence and mean intake
    across demographic groups for multiple survey periods.

    Args:
    - survey_data: a dictionary mapping survey period labels to
      their corresponding prepared DataFrames.
    - demo: a demographic variable used to group respondents.
    - supplements: a list of supplement intake variables to analyze.

    Returns:
    - A DataFrame containing supplement intake prevalence and
      mean intake for each demographic group and survey period.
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
            on="Group"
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
    Calculate differences in supplement intake prevalence and
    mean intake between two survey periods.

    Args:
    - df_rq3: a DataFrame containing RQ3 analysis results for
      both survey periods.
    - supplements: a list of supplement intake variables to compare.

    Returns:
    - A DataFrame containing prevalence differences and
      mean intake differences for each demographic group.
    """
    results = []

    for group in df_rq3["Group"].unique():
        group_data = df_rq3[df_rq3["Group"] == group]

        # identify the two survey years
        mask_2023 = group_data["Survey Year"] == "2021-2023"
        mask_2020 = group_data["Survey Year"] == "2017-2020"

        if not mask_2023.any() or not mask_2020.any():
            continue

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


def rq3_sample_size(survey_data: dict[str, pd.DataFrame],
                    demo: str, supplements: list[str]) -> pd.DataFrame:
    """
    Calculate sample sizes for supplement intake variables
    across demographic groups and survey periods.

    Args:
    - survey_data: a ictionary mapping survey period labels to
      their corresponding prepared DataFrames.
    - demo: a demographic variable used to group respondents.
    - supplements: a list of supplement intake variables to analyze.

    Returns:
    - A DataFrame containing the response counts for supplement
      intake and each individual supplement by group and period.
    """
    result = []

    for year, df in survey_data.items():

        # calculate supplement prevalence
        df_prevalence = rq1_analysis(df, [demo])

        # calculate supplement response counts by demographic group
        df_mean = df.groupby(demo)[supplements].count().reset_index()
        df_mean = df_mean.rename(columns={
            demo: "Group",
            **{supp: f"Total Responses to {supp}" for supp in supplements}
        })

        # merge supplement intake and supplement response counts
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
        "Total Responses": "Total Responses to Supplement Intake"
        })

    return df_sample_size


def rq3_visualization(df_rq3: pd.DataFrame, demo: str,
                      supplements: list[str], filename: str) -> None:
    """
    Visualize supplement intake prevalence and mean intake
    across demographic groups and survey periods.

    Args:
    - df_rq3: a DataFrame containing RQ3 analysis results.
    - demo: a demographic variable used to group respondents.
    - supplements: a list of supplement intake variables to visualize.
    - filename: a string representing the name of the output png file.

    Saves:
    - png files containing grouped bar plots comparing the two
      survey periods for prevalence and mean intake of each supplement.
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
    _wrap_labels(axs[0], 15)

    for i, supp in enumerate(supplements):

        sns.barplot(data=df_rq3, x="Group", y=f"Mean {supp}",
                    ax=axs[i + 1], hue="Survey Year",
                    legend=True, palette="colorblind")

        sns.move_legend(axs[i + 1], "upper center")

        axs[i + 1].set_title(f"Mean Intake of {supp} by {demo}")
        axs[i + 1].set_ylabel(supp)
        axs[i + 1].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[i + 1].containers:
            axs[i + 1].bar_label(container, fmt="%.1f", padding=3)

        # wrap the x-axis labels to avoid overlap
        _wrap_labels(axs[i + 1], 15)

    plt.tight_layout()
    plt.savefig(filename)
    plt.close(fig)
