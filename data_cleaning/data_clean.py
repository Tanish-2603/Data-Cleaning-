# Import libraries
import numpy as np
import pandas as pd

# Load the dataset
df = pd.read_csv(
    r"C:\Users\TANISH\Desktop\Project Python\data_cleaning\employee_dataset_50000.csv"
)

# Display first 5 rows
print(df.head())

# Check missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# -----------------------------
# Handle Missing Values
# -----------------------------

# Fill missing salary with mean salary
df["Salary (INR)"] = df["Salary (INR)"].fillna(df["Salary (INR)"].mean())

# Fill missing performance rating with mean rating
df["Performance Rating"] = df["Performance Rating"].fillna(
    df["Performance Rating"].mean()
)

# Replace infinity values with NaN
df.replace([np.inf, -np.inf], np.nan, inplace=True)

# Fill missing values only in numeric columns
numeric_columns = df.select_dtypes(include=np.number).columns
df[numeric_columns] = df[numeric_columns].fillna(df[numeric_columns].mean())

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# -----------------------------
# Replace Negative Salaries
# -----------------------------
salary_mean = df["Salary (INR)"].mean()

df["Salary (INR)"] = np.where(
    df["Salary (INR)"] < 0,
    salary_mean,
    df["Salary (INR)"]
)

# -----------------------------
# Remove Salary Outliers
# -----------------------------
salary_mean = df["Salary (INR)"].mean()
salary_std = df["Salary (INR)"].std()

lower_bound = salary_mean - (3 * salary_std)
upper_bound = salary_mean + (3 * salary_std)

df = df[
    (df["Salary (INR)"] >= lower_bound) &
    (df["Salary (INR)"] <= upper_bound)
]

# -----------------------------
# Save Cleaned Dataset
# -----------------------------
df.to_csv("cleaned_indian_employee_dataset.csv", index=False)

print("\nData cleaning completed!")
print("Saved as 'cleaned_indian_employee_dataset.csv'")

# Display dataset information
print("\nShape of cleaned dataset:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nFirst 5 rows:")
print(df.head())