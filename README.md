# Job Market Intelligence & Salary Prediction

An end-to-end data analytics and machine learning project that explores
data science job-market and salary trends, builds an estimated salary
prediction model, and presents insights through an interactive Streamlit
app.

## Project Overview

This project analyzes job salary records to understand how salaries vary
across experience levels, job titles, work years, company locations,
employment types, company sizes, and remote-work arrangements.

It combines data cleaning, SQL analysis, exploratory data analysis,
dashboarding, machine learning, and a simple web application.

## Technologies Used

-   **Excel** --- data cleaning and duplicate checks
-   **MySQL** --- SQL-based salary and job-market analysis
-   **Python** --- analysis, preprocessing, and model development
-   **Pandas & NumPy** --- data manipulation
-   **Matplotlib & Seaborn** --- exploratory visualizations
-   **Scikit-learn** --- machine learning pipelines and model evaluation
-   **Power BI** --- interactive analytics dashboard
-   **Streamlit** --- interactive salary prediction app
-   **Joblib** --- saving and loading the trained model

## Dataset

The project uses a cleaned data science salaries dataset containing
records from **2020--2023**.

Main fields include:

-   `work_year`
-   `experience_level`
-   `employment_type`
-   `job_title`
-   `salary`
-   `salary_currency`
-   `salary_in_usd`
-   `employee_residence`
-   `remote_ratio`
-   `company_location`
-   `company_size`

The analysis dataset contains approximately **2,584 records**. Dataset
findings describe the available records and should not be interpreted as
proof of cause and effect.

## Project Workflow

1.  **Excel Data Cleaning**
    -   Checked the dataset structure and values
    -   Checked missing values and duplicate records
    -   Prepared a cleaned dataset for analysis
2.  **MySQL Analysis**
    -   Calculated average, minimum, and maximum salaries
    -   Compared salaries by experience level and job title
    -   Analyzed salary patterns by location, company size, employment
        type, remote ratio, and work year
3.  **Python Exploratory Data Analysis**
    -   Loaded and explored the cleaned data using Pandas
    -   Summarized salary patterns and job-market attributes
    -   Created visualizations to support analysis
4.  **Power BI Dashboard**
    -   Built KPI cards and charts for salary and job-market insights
    -   Included salary comparisons by experience, job title, location,
        and year
5.  **Machine Learning**
    -   Prepared input features and salary target
    -   Split the data into training and test sets
    -   Trained and compared Linear Regression, Random Forest, and
        Gradient Boosting models
    -   Evaluated models using MAE, RMSE, and R²
6.  **Streamlit Application**
    -   Displays salary-market overview KPIs and charts
    -   Accepts job attributes as user inputs
    -   Predicts an estimated annual salary in USD

## Model Evaluation

Results from the held-out test set:

  Model                 MAE (USD)   RMSE (USD)   R² Score
  ------------------- ----------- ------------ ----------
  Linear Regression     39,683.88    53,108.37     0.3552
  Random Forest         40,406.90    55,705.03     0.2906
  Gradient Boosting     39,607.54    51,910.54     0.3839

Gradient Boosting performed best among these three models on this test
set. The model's performance is moderate, so predictions should be
treated as estimates rather than guaranteed salary values.

## Run the Streamlit App

### Requirements

-   Python environment with the project's dependencies installed
-   The cleaned CSV dataset
-   The saved model file `salary_predictor.pkl`

### Project files

Make sure these files are in the project folder:

-   `app.py`
-   `ds_salaries_cleane.csv`
-   `salary_predictor.pkl`

### Launch

Open Command Prompt in the project folder and run Streamlit using the
same Anaconda Python environment used to train/save the model:

``` cmd
C:\ProgramData\anaconda3\python.exe -m streamlit run C:\Users\SSK\Desktop\Job_market_analysis\app.py
```

Streamlit will open the app in your browser. If it does not open
automatically, follow the local URL shown in the terminal.

## Limitations

-   The dataset covers historical records from 2020--2023 and may not
    reflect current salary offers.
-   Salary patterns are observational and do not establish causation.
-   Model accuracy is limited; predictions may differ from actual
    compensation.
-   Some job titles or locations may have relatively few records, which
    can affect estimates.

## Future Improvements

-   Add more recent and diverse salary data
-   Improve feature engineering and model tuning
-   Compare additional regression models and validation methods
-   Add filters and richer visualizations to the Streamlit app
-   Deploy the app online
-   Publish the Power BI dashboard and project documentation

## Application Screenshots

### Streamlit Dashboard Overview
![Dashboard View 1](Screenshots/Dashboard View 1.png)

### Job Market Analytics Charts
![Dashboard View 2](Screenshots/Dashboard View 1.png)

### Salary Prediction
![Dashboard View 3](Screenshots/Dashboard View 1.png)

## Project Repository
[View the complete project on GitHub](https://github.com/Bhakti1613/Job-Market-Intelligence-Salary-Prediction)


## Author

B.E. Information Technology Graduate \| Data Analytics & Machine
Learning Project
