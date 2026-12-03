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


def wrap_labels(ax, width):
    """
    Wrap the x-axis labels of a given axis to a specified width.
    """
    labels = []
    for label in ax.get_xticklabels():
        text = label.get_text()
        labels.append(textwrap.fill(text, width))

    ax.set_xticks(ax.get_xticks(), labels, rotation=0, ha='center')


def rq1_analysis(df: pd.DataFrame) -> None:
    """
    Analyze the prevalence of supplement intake by demographics.
    """
    # create new df recording prevalence of supplement intake by demographics
    df_rq1 = pd.DataFrame()

    # find prevalence of supplement intake by demographics
    demographics = ["Age", "Gender", "Race or Ethnicity", "Education Level"]
    for demo in demographics:
        grouped = df.groupby(demo)["Supplement Intake"].agg(["sum", "count"])
        grouped["Prevalence"] = grouped["sum"] / grouped["count"] * 100
        grouped = grouped.reset_index().rename(columns={demo: "Group"})
        grouped["Demographics"] = demo
        df_rq1 = pd.concat([df_rq1, grouped], ignore_index=True)

    # visualize the prevalence of supplement intake by demographics
    fig, axs = plt.subplots(nrows=1, ncols=4, figsize=(45, 7))
    axs_count = 0
    for demo in demographics:
        demo_mask = df_rq1["Demographics"] == demo
        sns.barplot(data=df_rq1[demo_mask], x="Group", y="Prevalence",
                    ax=axs[axs_count], width=0.5)
        axs[axs_count].set_ylim(0, 100)
        axs[axs_count].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[axs_count].set_ylabel("Supplement Intake Prevalence (%)")
        axs[axs_count].set_xlabel(demo)
        wrap_labels(axs[axs_count], 15)
        axs_count += 1
    
    plt.savefig(f"prevalence_of_supplement_intake_by_demographic_groups.png")
