import numpy as np
import pandas as pd

np.random.seed(42)
n = 600

df = pd.DataFrame({
    "student_id": range(1, n + 1),
    "age": np.random.randint(18, 26, n),
    "score": np.random.normal(68, 14, n).clip(0, 100).round(1),
    "attendance": np.random.uniform(55, 100, n).round(1),
    "department": np.random.choice(["CS", "IT", "ECE", "ME", "CE"], n),
    "year": np.random.choice([1, 2, 3, 4], n)
})

df.loc[np.random.choice(df.index, 20, replace=False), "attendance"] = np.nan
df.to_csv("students_eda.csv", index=False)

df = pd.read_csv("students_eda.csv")

print("Part A - Basic Exploration")
print(df.head())
print(df.tail())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

print("\nData Cleaning")
print("Missing values:")
print(df.isnull().sum())

df["attendance"] = df["attendance"].fillna(df["attendance"].mean())
print("\nMissing values after fill:")
print(df.isnull().sum())

print("\nDescriptive Statistics")
desc = df.describe()
print(desc)

print("\nInterpretation")
print(f"Mean score: {df['score'].mean():.2f}")
print(f"Min score : {df['score'].min():.2f}")
print(f"Max score : {df['score'].max():.2f}")
print(f"Std score : {df['score'].std():.2f}")

print("\nCategorical Analysis")
print("Unique departments:", df["department"].unique())
print("Department frequency:")
print(df["department"].value_counts())

print("\nPart B")
filtered = df[(df["score"] > 75) & (df["attendance"] > 80)]
print("Filtered rows (score > 75 and attendance > 80):")
print(filtered.head())

df["performance"] = np.where(df["score"] >= 75, "High", "Average")
print("\nNew column 'performance':")
print(df[["score", "performance"]].head())

sorted_df = df.sort_values(by="score", ascending=False)
print("\nTop 5 by score:")
print(sorted_df.head())

grouped = df.groupby("department")["score"].mean()
print("\nMean score by department:")
print(grouped)

print("\nPart C")
print("Q1: EDA is Exploratory Data Analysis.")
print("It helps us understand structure, patterns, missing values, outliers, and relationships before modeling.")

above_avg = df[df["score"] > df["score"].mean()]
print("\nQ2 - Rows where score > average:")
print(above_avg.head())

print("\nQ3: describe() gives count, mean, std, min, quartiles, and max.")
print("It helps understand spread, center, and possible outliers.")

print("\nPart D")
prompt = "Explain EDA steps using Pandas with examples."
ai_output = """
EDA with Pandas usually starts with loading data using pd.read_csv().
Then we inspect shape, column names, head(), info(), and describe().
Next we handle missing values, check unique categories, and filter rows.
Finally, we summarize patterns before moving to visualization or modeling.
"""
print("Prompt:", prompt)
print("AI Output:", ai_output)
print("Evaluation:")
print("The explanation is correct and meaningful.")
print("It covers core EDA steps in the right order.")
print("It can be improved by adding concrete code examples for filtering and grouping.")