# Day 25 AM – Logic and Explanations

## Part A

### Basic Exploration
- `head()` shows the first 5 rows and `tail()` shows the last 5 rows.
- `shape` tells us the number of rows and columns.
- `columns` lists all column names.

### Data Cleaning
- `isnull().sum()` identifies missing values in each column.
- Missing `attendance` values are filled using the column mean.
- This keeps the dataset size unchanged and avoids dropping rows.

### Descriptive Statistics
- `describe()` summarizes numeric columns.
- Important values:
  - **mean** → average value
  - **min** → smallest value
  - **max** → largest value
  - **std** → spread of values around the mean

### Categorical Analysis
- `unique()` lists distinct category values.
- `value_counts()` shows frequency of each category.
- This helps identify class imbalance and category distribution.

## Part B

### Filtering
- Multiple conditions are combined using `&`.
- Example: `score > 75` and `attendance > 80`.

### New Column
- A new `performance` column is created from `score`.
- If score is 75 or above → `High`, otherwise → `Average`.

### Sorting
- `sort_values(by="score", ascending=False)` ranks rows from highest to lowest score.

### Grouping
- `groupby("department")["score"].mean()` computes average score for each department.
- This helps compare departmental performance.

## Part C

### Q1 — What is EDA?
EDA stands for Exploratory Data Analysis.

It is important because it helps:
- understand data structure
- detect missing values
- identify outliers
- inspect distributions
- prepare data before machine learning

### Q2 — Filter rows greater than average
```python
above_avg = df[df["score"] > df["score"].mean()]
```

### Q3 — Insights from `describe()`
From `describe()` we can get:
- average trend using mean
- spread using std
- smallest and largest values using min and max
- quartiles to understand distribution concentration

## Part D

### AI Evaluation
- The AI explanation is correct.
- It includes the major EDA steps in a meaningful order.
- It would be stronger if it added practical Pandas code snippets.  