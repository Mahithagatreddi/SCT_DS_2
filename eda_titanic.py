import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/train.csv")

# -------------------
# Basic Information
# -------------------
print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistics:")
print(df.describe())

# -------------------
# Data Cleaning
# -------------------

# Fill Age missing values
df["Age"] = df["Age"].fillna(df["Age"].median())

# Fill Embarked
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

# Drop Cabin
df.drop("Cabin", axis=1, inplace=True)

# -------------------
# Visualizations
# -------------------

# 1 Survival Count
plt.figure(figsize=(6,4))
sns.countplot(x="Survived", data=df)
plt.title("Survival Count")
plt.savefig("images/survival_count.png")
plt.show()

# 2 Gender Distribution
plt.figure(figsize=(6,4))
sns.countplot(x="Sex", data=df)
plt.title("Gender Distribution")
plt.savefig("images/gender_distribution.png")
plt.show()

# 3 Survival by Gender
plt.figure(figsize=(6,4))
sns.countplot(x="Sex", hue="Survived", data=df)
plt.title("Survival by Gender")
plt.savefig("images/survival_by_gender.png")
plt.show()

# 4 Passenger Class Distribution
plt.figure(figsize=(6,4))
sns.countplot(x="Pclass", data=df)
plt.title("Passenger Class Distribution")
plt.savefig("images/passenger_class.png")
plt.show()

# 5 Survival by Class
plt.figure(figsize=(6,4))
sns.countplot(x="Pclass", hue="Survived", data=df)
plt.title("Survival by Passenger Class")
plt.savefig("images/survival_by_class.png")
plt.show()

# 6 Age Distribution
plt.figure(figsize=(8,4))
sns.histplot(df["Age"], bins=20, kde=True)
plt.title("Age Distribution")
plt.savefig("images/age_distribution.png")
plt.show()

# 7 Fare Distribution
plt.figure(figsize=(8,4))
sns.histplot(df["Fare"], bins=20, kde=True)
plt.title("Fare Distribution")
plt.savefig("images/fare_distribution.png")
plt.show()

# 8 Correlation Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(
    df.select_dtypes(include=['number']).corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.savefig("images/correlation_heatmap.png")
plt.show()