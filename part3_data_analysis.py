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


# demographic and supplement and supplement intake columns of interest
demographics = ["Age", "Gender", "Race or Ethnicity", "Education Level"]
supplements = ["Vitamin C (mg)", "Vitamin D (mcg)", "Calcium (mg)", "Magnesium (mg)"]


def wrap_labels(ax, width):
    """
    Wrap the x-axis labels of a given axis to a specified width.
    """
    labels = []
    for label in ax.get_xticklabels():
        text = label.get_text()
        labels.append(textwrap.fill(text, width))

    ax.set_xticks(ax.get_xticks(), labels, rotation=0, ha='center')


def rq1_analysis(df: pd.DataFrame) -> pd.DataFrame:
    """
    Take in a DataFrame containg demographic and supplement intake information,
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


def rq1_visualization(df_rq1: pd.DataFrame, year: int) -> None:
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


def rq2_analysis(df: pd.DataFrame) -> pd.DataFrame:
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


def rq2_visualization(df: pd.DataFrame, year: int, outlier: bool = False) -> None:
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
