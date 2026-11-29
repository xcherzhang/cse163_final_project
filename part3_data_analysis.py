"""
Cher Zhang
CSE 163 AA
Final Project Part 3 - Report & Code

"""

# import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def rq1_analysis(df: pd.DataFrame) -> None:
    """
    Analyze the prevalence of supplement intake by demographics.
    """
    # create new df recording prevalence of supplement intake by demographics
    df_rq1 = pd.DataFrame()

    # find prevalence of supplement intake by demographics
    demographics = ["Age", "Gender", "Race/Ethnicity", "Education Level"]
    for demo in demographics:
        grouped = df.groupby(demo)["Supplement Intake"].agg(["sum", "count"])
        grouped["Prevalence"] = grouped["sum"] / grouped["count"] * 100
        grouped = grouped.reset_index().rename(columns={demo: "Group"})
        grouped["Demographics"] = demo
        df_rq1 = pd.concat([df_rq1, grouped], ignore_index=True)

    # visualize the prevalence of supplement intake by demographics
    fig, axs = plt.subplots(4, figsize=(20, 30))
    axs_count = 0
    for demo in demographics:
        demo_mask = df_rq1["Demographics"] == demo
        sns.barplot(data=df_rq1[demo_mask],
                    x="Group", y="Prevalence", ax=axs[axs_count])
        axs[axs_count].set_title(f"Prevalence of Supplement Intake by {demo}")
        axs[axs_count].set_ylabel("Supplement Intake Prevalence (%)")
        axs[axs_count].set_xlabel(demo)
        axs_count += 1
    
    plt.savefig(f"prevalence_of_supplement_intake_by_demographic_groups.png")
