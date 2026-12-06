"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

"""

# import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import textwrap

sns.set_theme(style="whitegrid")


def wrap_labels(ax, width):
    """
    Wrap the x-axis labels of a given axis to a specified width.
    """
    labels = []
    for label in ax.get_xticklabels():
        text = label.get_text()
        labels.append(textwrap.fill(text, width))

    ax.set_xticks(ax.get_xticks(), labels, rotation=0, ha='center')


def rq1_analysis(df: pd.DataFrame, demographics: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing demographic and supplement intake information,
    calculate the prevalence of supplement intake by demographics,
    and return a DataFrame containing the results.
    """
    # create new df recording prevalence of supplement intake by demographics
    df_rq1 = pd.DataFrame()

    # find prevalence of supplement intake by demographics
    for demo in demographics:
        grouped = df.groupby(demo)["Supplement Intake"].agg(["sum", "count"])
        grouped["Prevalence"] = grouped["sum"] / grouped["count"] * 100
        grouped = grouped.reset_index().rename(columns={demo: "Group",
                                                        "sum": "Yes Responses",
                                                        "count": "Total Responses"})
        grouped["Demographics"] = demo
        df_rq1 = pd.concat([df_rq1, grouped], ignore_index=True)

    # reorder the columns for better readability
    df_rq1 = df_rq1[["Demographics", "Group", "Yes Responses",
                     "Total Responses", "Prevalence"]]

    return df_rq1


def rq1_visualization(df_rq1: pd.DataFrame, demographics: list[str],
                      year: int) -> None:
    """
    Take in a DataFrame containing demographic and supplement intake information
    and survey year, visualize the prevalence of supplement intake by demographics
    in bar plots.
    """
    # set up the figure and axes for the bar plots
    fig, axs = plt.subplots(nrows=1, ncols=4, figsize=(30, 4))

    axs_count = 0

    # visualize the prevalence of supplement intake by demographics
    for demo in demographics:
        demo_mask = df_rq1["Demographics"] == demo

        sns.barplot(data=df_rq1[demo_mask], x="Group", y="Prevalence",
                    ax=axs[axs_count], width=0.5,
                    hue="Group", legend=False, palette="colorblind")

        axs[axs_count].set_ylim(0, 100)
        axs[axs_count].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[axs_count].set_ylabel("Supplement Intake Prevalence (%)")
        axs[axs_count].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[axs_count].containers:
            axs[axs_count].bar_label(container, fmt="%.1f", padding=3)

        # wrap the x-axis labels to avoid overlap
        wrap_labels(axs[axs_count], 15)

        # adjust the layout to prevent overlap
        plt.tight_layout()

        axs_count += 1
    
    plt.savefig(f"rq1_{year}_prevalence_by_demographics.png")


def rq2_analysis(df: pd.DataFrame, demographics: list[str],
                 supplements: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing demographic and supplement intake information,
    calculate the statistics of vitamin C, vitamin D, calcium, and magnesium intake
    by demographic groups, and return a DataFrame containing the results.
    """
    # create new df recording statistics of
    #  vitamin C, vitamin D, calcium, and magnesium intake by demographics
    df_rq2 = pd.DataFrame()

    for demo in demographics:
        for supp in supplements:
            grouped = df.groupby(demo)[supp].describe()
            grouped = grouped.reset_index().rename(columns={demo: "Group",
                                                            "count": "Total Responses",
                                                            "mean": "Mean Intake",
                                                            "std": "Standard Deviation",
                                                            "min": "Minimum Intake",
                                                            "25%": "25th Percentile",
                                                            "50%": "Median Intake",
                                                            "75%": "75th Percentile",
                                                            "max": "Maximum Intake"})
            grouped["Demographics"] = demo
            grouped["Supplement"] = supp
            df_rq2 = pd.concat([df_rq2, grouped], ignore_index=True)

    # reorder the columns for better readability
    df_rq2 = df_rq2[["Supplement", "Demographics"] +
                    [col for col in df_rq2.columns
                     if col not in ["Supplement", "Demographics"]]]

    return df_rq2


def rq2_visualization(df: pd.DataFrame, demographics: list[str],
                      supplements: list[str], year: int,
                      outlier: bool = False) -> None:
    """
    Take in a DataFrame containing demographic and supplement intake information,
    a True or False value indicating whether to include outliers in the box plots,
    and survey year. Visualize the intake of vitamin C, vitamin D, calcium, and magnesium
    by demographic groups by graphing individual observations along with the box plots.
    """
    # visualize the distribution and statistics of
    # vitamin C, vitamin D, calcium, and magnesium intake
    for supp in supplements:

        # set up the figure and axes for each supplement
        fig, axs = plt.subplots(nrows=1, ncols=4, figsize=(30, 4))
        axs_count = 0

        for demo in demographics:

            # forgive the commented-out stripplot code for plot readability
            # sns.stripplot(data=df, x=demo, y=supp, ax=axs[axs_count],
            #               alpha=0.1, jitter=True, hue=demo, palette="dark:black",
            #               legend=False)

            sns.boxplot(data=df, x=demo, y=supp, ax=axs[axs_count],
                        hue=demo, palette="colorblind", legend=False,
                        width=0.5, showfliers=outlier)

            sns.pointplot(data=df, x=demo, y=supp, ax=axs[axs_count],
                          color="black", marker="D", errorbar=("ci", 95),
                          linestyle="none",legend=False)
        
            axs[axs_count].set_title(f"Intake of {supp} by {demo}")
            axs[axs_count].set_ylabel(f"{supp}")
            axs[axs_count].set(xlabel=None)

            # wrap the x-axis labels to avoid overlap
            wrap_labels(axs[axs_count], 15)

            # adjust the layout to prevent overlap
            plt.tight_layout()

            axs_count += 1

        plt.savefig(f"rq2_{year}_{supp.lower()}_{'with_outliers' if outlier else 'without_outliers'}.png")


def rq3_analysis(survey_data: dict, demo: str,
                 supplements: list[str]) -> pd.DataFrame:
    """
    Take in a dictionary containing survey data for 2020 and 2023,
    a demographic column of interest, and a list of supplement columns of interest.
    Calculate the prevalence of supplement intake and mean supplement intake by group
    for each survey year, and return a DataFrame containing the results.
    """
    df_lst = []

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
        df_result["Year"] = year

        # store the one survey result in the list
        df_lst.append(df_result)

    # merge results from both survey periods
    df_rq3 = pd.concat(df_lst, ignore_index=True)

    # calculate prevalence differences
    mask_2023 = df_rq3["Year"] == 2023
    mask_2020 = df_rq3["Year"] == 2020
    df_rq3["Prevalence Difference"] = df_rq3.loc[mask_2023, "Prevalence"].values - df_rq3.loc[mask_2020, "Prevalence"].values

    # calculate mean intake differences
    for supp in supplements:
        df_rq3[f"Mean {supp} Difference"] = df_rq3.loc[mask_2023, f"Mean {supp}"].values - df_rq3.loc[mask_2020, f"Mean {supp}"].values

    return df_rq3


def rq3_difference(df_rq3: pd.DataFrame, demo: str, supplements: list[str]) -> pd.DataFrame:
    """
    Take in a DataFrame containing the results of RQ3 analysis,
    a demographic column of interest, and a list of supplement columns of interest.
    Calculate the prevalence differences and mean intake differences by group
    for each supplement, and return a DataFrame containing the results.
    """
    # create new df recording prevalence differences and mean intake differences by group
    df_diff = pd.DataFrame()

    # calculate prevalence differences and mean intake differences by group
    for supp in supplements:
        grouped = df_rq3.groupby("Group")[["Prevalence Difference", f"Mean {supp} Difference"]].mean().reset_index()
        grouped["Demographics"] = demo
        grouped["Supplement"] = supp
        df_diff = pd.concat([df_diff, grouped], ignore_index=True)

    # reorder the columns for better readability
    df_diff = df_diff[["Supplement", "Demographics", "Group",
                       "Prevalence Difference", f"Mean {supp} Difference"]]

    return df_diff


def rq3_visualization(df_rq3: pd.DataFrame, demo: str,
                      supplements: list[str]) -> None:
        """
        Take in a DataFrame containing the results of RQ3 analysis,
        a demographic column of interest, and a list of supplement columns of interest.
        Visualize the prevalence differences and mean intake differences by group
        for each supplement in bar plots.
        """
        # set up the figure and axes for the bar plots
        fig, axs = plt.subplots(nrows=1, ncols=5, figsize=(30, 4))
    
        sns.barplot(data=df_rq3, x="Group", y="Prevalence",
                    ax=axs[0], width=0.5, hue="Year", legend=True,
                    palette="colorblind")

        axs[0].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[0].set_ylabel("Supplement Intake Prevalence (%)")
        axs[0].set(xlabel=None)

        # add bar labels to the bars
        for container in axs[0].containers:
            axs[0].bar_label(container, fmt="%.1f", padding=3)
        
        # wrap the x-axis labels to avoid overlap
        wrap_labels(axs[axs_count], 15)
        
        # adjust the layout to prevent overlap
        plt.tight_layout()
        
        axs_count += 1
            
        plt.savefig(f"rq1_{year}_prevalence_by_demographics.png")