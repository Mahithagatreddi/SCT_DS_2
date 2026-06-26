# SkillCraft Technology - Data Science Internship

# Task 2: Data Cleaning and Exploratory Data Analysis (EDA)

## Objective

Perform Data Cleaning and Exploratory Data Analysis (EDA) on the Titanic dataset to understand the data, identify missing values, discover relationships between variables, and visualize important patterns affecting passenger survival.

---

## Dataset

- **Dataset:** Titanic - Machine Learning from Disaster
- **Source:** Kaggle
- **File Used:** train.csv

---

## Tools & Libraries

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## Project Structure

```
SCT_DS_2/
│
├── data/
│   └── train.csv
│
├── images/
│   ├── survival_count.png
│   ├── gender_distribution.png
│   ├── survival_by_gender.png
│   ├── passenger_class.png
│   ├── survival_by_class.png
│   ├── age_distribution.png
│   ├── fare_distribution.png
│   └── correlation_heatmap.png
│
├── eda_titanic.py
└── README.md
```

---

## Data Cleaning

The following preprocessing steps were performed:

- Checked dataset information
- Identified missing values
- Filled missing values in **Age** using the median
- Filled missing values in **Embarked** using the mode
- Dropped the **Cabin** column due to excessive missing values
- Verified the cleaned dataset

---

## Exploratory Data Analysis

The following visualizations were created:

- Survival Count
- Gender Distribution
- Survival by Gender
- Passenger Class Distribution
- Survival by Passenger Class
- Age Distribution
- Fare Distribution
- Correlation Heatmap

---

## Key Insights

- Female passengers had a significantly higher survival rate than male passengers.
- First-class passengers survived more frequently than passengers in lower classes.
- Most passengers were between 20 and 40 years of age.
- Passenger fares were highly skewed, with a few passengers paying very high fares.
- Passenger class showed a strong relationship with survival.
- Age had a relatively weak correlation with survival.

---

## How to Run

### Install Required Libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### Run the Project

```bash
python eda_titanic.py
```

---

## Output

The program:

- Cleans the dataset
- Displays dataset statistics
- Generates multiple visualizations
- Saves all graphs inside the **images** folder

---

## Skills Demonstrated

- Data Cleaning
- Handling Missing Values
- Exploratory Data Analysis (EDA)
- Data Visualization
- Statistical Summary
- Correlation Analysis
- Python Programming
- Pandas
- Matplotlib
- Seaborn

---

## Author

**Mahitha Gatreddi**

SkillCraft Technology Data Science Internship"# SCT_DS_2" 
