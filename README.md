## Patterns and Demographic Differences in Dietary Supplement Use in the United States
### Project Overview
This project analyzes demographic patterns in dietary supplement use and supplement-derived nutrient intake in the United States using data from the National Health and Nutrition Examination Survey (NHANES).

Three research questions (RQ1-3) aim to examine:
1. (RQ1) Differences in supplement-use prevalence across demographic groups.
2. (RQ2) Differences in supplement-derived vitamin C, vitamin D, calcium, and magnesium intake across demographic groups.
3. (RQ3) Changes in supplement use and nutrient intake between the 2017–2020 and 2021–2023 survey periods.

### Downloads & Installation
Software requirements:
- Python 3.13
- Python libraries:
    - Pandas
    - NumPy
    - Matplotlib
    - Seaborn
    - SciPy

In the terminal, install the required libraries using:
```
python -m pip install pandas numpy matplotlib seaborn scipy
```

### Project Files

| File | Description |
| :--- | :--- |
| `part3_configuration.py` | Defines dataset filenames, variable mappings, and demographic categories.
| `part3_data_processing.py` | Loads, merges, filters, and prepares NHANES datasets for data analysis. |
| `part3_main.py` | Coordinates the main data processing, analysis, and visualization workflow. |
| `part3_data _analysis.py` | Calculates supplement-use prevalence and nutrient-intake statistics and generates visualizations for each research question. |
| `part3_stats_testing.py` | Performs statistical tests and applies Bonferroni correction. |
| `part3_test1.py` | Tests data processing functions using sample datasets and assertions. |
| `part3_test2.py` | Tests statistical testing functions using sample datasets and assertions. |

### Data Preparation
The NHANES datasets required for the analysis are included in this repository:

| File | Dataset |
| :--- | :--- |
|`DEMO_L.xpt` | NHANES 2021-2023 Demographic Variables and Sample Weights |
| `DSQTOT_L.xpt` | NHANES 2021-2023 Dietary Supplement Use 30-Day - Total Dietary Supplements |
| `P_DEMO.xpt` | NHANES 2017-2020 Demographic Variables and Sample Weights |
| `P_DSQTOT.xpt` | NHANES 2017-2020 Dietary Supplement Use 30-Day - Total Dietary Supplements |

No additional dataset downloads are required.
Ensure that the file paths in `part3_configuration.py` correspond to the locations of these files in the repository.

### Instructions to Run the Project
1. Clone or download the project repository.
2. Install the required Python libraries listed in [Downloads & Installation](#downloads--installation).
3. Ensure that the dataset paths in part3_configuration.py match their actual locations.
4. Open a terminal and navigate to the project directory.
5. Run the main program for data analysis:
    ```
    python part3_main.py
    ```
7. Run the statistical testing module:
    ```
    python part3_stats_testing.py
    ```
9. To verify the functionality of the project, execute the following test files by:
    ```
    python part3_test1.py
    python part3_test2.py
    ```
    > The test modules use sample datasets and assertions to verify data processing, statistical calculations, and analysis results. They also check whether visualization files are generated successfully.

### Expected Output Files

