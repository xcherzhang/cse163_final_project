## Patterns and Demographic Differences in Dietary Supplement Use in the United States

### Project Overview
This project analyzes demographic patterns in dietary supplement use and supplement-derived nutrient intake in the United States using data from the National Health and Nutrition Examination Survey (NHANES).

Three research questions (RQ1-3) aim to examine:
1. RQ1: Differences in supplement-use prevalence across demographic groups.
2. RQ2: Differences in supplement-derived vitamin C, vitamin D, calcium, and magnesium intake across demographic groups.
3. RQ3: Changes in supplement use and nutrient intake between the 2017–2020 and 2021–2023 survey periods.

### Downloads & Installation
Software requirements:
- Python 3.13
- Python libraries:
    - pandas
    - NumPy
    - Matplotlib
    - Seaborn
    - SciPy

Install the required libraries using the following command in the terminal:
```
python -m pip install pandas numpy matplotlib seaborn scipy
```

### Project Files

| File | Description |
| :--- | :--- |
| `part3_configuration.py` | Defines dataset filenames, variable mappings, and demographic categories. |
| `part3_data_processing.py` | Loads, merges, filters, and prepares NHANES datasets for data analysis. |
| `part3_data_analysis.py` | Calculates supplement-use prevalence and nutrient-intake statistics and generates visualizations for each research question. |
| `part3_main.py` | Coordinates the main data processing, analysis, and visualization workflow. |
| `part3_stats_testing.py` | Performs statistical tests and applies Bonferroni correction. |
| `part3_test_data.py` | Defines sample datasets for the test module. |
| `part3_test1.py` | Tests data processing functions using sample datasets and assertions. |
| `part3_test2.py` | Tests statistical testing functions using sample datasets and assertions. |

> Note: Files with the part2_ prefix were created for exploratory data analysis (EDA). They are not required to run the final data analysis.

### Data Preparation
The NHANES datasets required for the analysis are included in this repository:

| File | Dataset |
| :--- | :--- |
|`DEMO_L.xpt` | NHANES 2021-2023 Demographic Variables and Sample Weights |
| `DSQTOT_L.xpt` | NHANES 2021-2023 Dietary Supplement Use 30-Day - Total Dietary Supplements |
| `P_DEMO.xpt` | NHANES 2017-2020 Demographic Variables and Sample Weights |
| `P_DSQTOT.xpt` | NHANES 2017-2020 Dietary Supplement Use 30-Day - Total Dietary Supplements |

> No additional dataset downloads are required. Ensure that the file paths in `part3_configuration.py` correspond to the locations of these files in the repository.

### Instructions to Run the Project
1. Clone or download the project repository.
2. Install the required Python libraries listed in [Downloads & Installation](#downloads--installation).
3. Ensure that the dataset paths in part3_configuration.py match their actual locations.
4. Open a terminal and navigate to the project directory.
5. Run the main program for data analysis:
    ```
    python part3_main.py
    ```
6. Run the statistical testing module:
    ```
    python part3_stats_testing.py
    ```
7. To verify the functionality of the project, execute the following test files by:
    ```
    python part3_test1.py
    python part3_test2.py
    ```
    > The test modules use sample datasets and assertions to verify data processing, statistical calculations, and analysis results. They also check whether visualization files are generated successfully.

### Expected Output Files
Running `part3_main.py` generates:
- **4 csv files** containing data analysis results for RQ1-3.
- **10 png files** with data visualization results for RQ1-3.
    > csv and png filenames use prefixes corresponding to the research question they address. For example, `rq1_analysis_results.csv` contains the analysis results for RQ1.

Running `part3_stats_testing.py` generates:
- **4 csv files** containing test statistic results for RQ1-3.
    > Similarly, csv filenames use prefixes corresponding to the research question they address. For example, `rq1_chi_square_results.csv` contains the test statistics examing the significance of observation in RQ1.

Running `part3_test1.py` generates:
- **3 png files** with data visualization results for testing sample datasets.
    > Same as above, test visualization filenames use prefixes corresponding to the research question and function being tested. For example, `rq1_test.png` is generated to verify that the RQ1 visualization function produces the expected plot.
