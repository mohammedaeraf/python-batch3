# Python Programming – Introduction to Pandas

## 1. What is Pandas?

**Pandas** is a Python library used for data manipulation and data analysis.

It helps us organize, process, filter, and analyse structured data.

Pandas is commonly used in:

- Data Analytics
- Business Intelligence
- Financial Analysis
- Sales Analysis
- Data Science
- Machine Learning

### Why do we need Pandas?

Imagine a company has thousands of customer records containing:

- Customer Name
- Age
- Email
- Purchase Amount
- Location

Working with such data using ordinary Python lists and dictionaries can become difficult.

Pandas makes it easier to organize and analyse this information in a tabular format, similar to an Excel spreadsheet.

## 2. Installing and Importing Pandas

Google Colab generally comes with Pandas pre-installed.

To use Pandas, import the library:

```python
import pandas as pd
```

Here:

- `import` loads a Python library.
- `pandas` is the library name.
- `pd` is an alias used to refer to Pandas.

We can now use Pandas functions through `pd`.

## 3. Understanding Pandas Data Structures

Pandas mainly provides two important data structures:

### A. Series

A Series is a one-dimensional labelled collection of data.

Example:

```python
import pandas as pd

marks = pd.Series([90, 85, 75, 95])

print(marks)
```

Output:

```text
0    90
1    85
2    75
3    95
dtype: int64
```

Notice that Pandas automatically assigns an index to each element.

### B. DataFrame

A DataFrame is a two-dimensional tabular structure consisting of rows and columns.

It is similar to an Excel worksheet or a database table.

Example:

```python
import pandas as pd

data = {
    "Name": ["John", "Arif", "Jasmin"],
    "Marks": [90, 89, 94]
}

data_frame = pd.DataFrame(data)

print(data_frame)
```

Output:

```text
     Name  Marks
0    John     90
1    Arif     89
2  Jasmin     94
```

Here:

- `Name` and `Marks` are column names.
- Each student represents a row.
- The numbers on the left are row indexes.

## 4. Creating a DataFrame from a Dictionary

Let's create a dataset containing five students and their marks.

```python
import pandas as pd

data = {
    "Name": ["John", "Arif", "Jasmin", "Rohan", "Kunal"],
    "Marks": [90, 89, 94, 67, 35]
}

data_frame = pd.DataFrame(data)

print(data_frame)
```

Output:

```text
     Name  Marks
0    John     90
1    Arif     89
2  Jasmin     94
3   Rohan     67
4   Kunal     35
```

**Explanation:**

- `data` is a Python dictionary.
- Dictionary keys become DataFrame column names.
- Dictionary values become the column data.
- `pd.DataFrame()` converts the dictionary into a DataFrame.

## 5. Displaying Data

We can display the entire DataFrame using:

```python
print(data_frame)
```

Pandas also provides useful functions for displaying records.

### Display the first five records

```python
print(data_frame.head())
```

### Display the first two records

```python
print(data_frame.head(2))
```

### Display the last two records

```python
print(data_frame.tail(2))
```

### Display dataset information

```python
print(data_frame.info())
```

### Display statistical summary

```python
print(data_frame.describe())
```

The `describe()` function provides statistical information about numerical columns, including count, mean, standard deviation, minimum and maximum.

## 6. Filtering Data – Selecting Specific Records

One of the most useful features of Pandas is filtering.

Suppose we want to identify students who scored 90 or above.

```python
data_frame_toppers = data_frame[data_frame["Marks"] >= 90]

print(data_frame_toppers)
```

Output:

```text
     Name  Marks
0    John     90
2  Jasmin     94
```

**Understanding the code:**

```python
data_frame["Marks"] >= 90
```

This checks every student's marks and returns True or False.

```python
data_frame[data_frame["Marks"] >= 90]
```

This returns only the rows where the condition is True.

We can use different comparison operators:

| Operator | Meaning                  |
| -------- | ------------------------ |
| `>`      | Greater than             |
| `<`      | Less than                |
| `>=`     | Greater than or equal to |
| `<=`     | Less than or equal to    |
| `==`     | Equal to                 |
| `!=`     | Not equal to             |

## 7. Adding a New Column to a DataFrame

Pandas allows us to add new columns easily.

Suppose students scoring 40 or above are considered Passed.

We can create a new column named `Passed`.

```python
data_frame["Passed"] = data_frame["Marks"] >= 40

print(data_frame)
```

Output:

```text
     Name  Marks  Passed
0    John     90    True
1    Arif     89    True
2  Jasmin     94    True
3   Rohan     67    True
4   Kunal     35   False
```

**Explanation:**

```python
data_frame["Passed"] = data_frame["Marks"] >= 40
```

- `data_frame["Passed"]` creates a new column.
- `data_frame["Marks"] >= 40` checks whether each student has passed.
- Pandas automatically stores the resulting Boolean values in the new column.

## 8. Selecting Specific Columns

Sometimes we may want to display only selected columns.

Example:

```python
print(data_frame["Name"])
```

This displays only the Name column as a Series.

To display multiple columns:

```python
print(data_frame[["Name", "Marks"]])
```

Notice that we use double square brackets when selecting multiple columns.

## 9. Sorting Data

We can sort records based on a particular column.

### Sort by marks in ascending order

```python
sorted_data = data_frame.sort_values(by="Marks")

print(sorted_data)
```

### Sort by marks in descending order

```python
sorted_data = data_frame.sort_values(by="Marks", ascending=False)

print(sorted_data)
```

The `ascending=False` argument sorts values from highest to lowest.

## 10. Calculating Statistics

Pandas provides convenient functions for performing calculations on DataFrame columns.

```python
print("Total Marks:", data_frame["Marks"].sum())

print("Average Marks:", data_frame["Marks"].mean())

print("Highest Marks:", data_frame["Marks"].max())

print("Lowest Marks:", data_frame["Marks"].min())

print("Number of Students:", data_frame["Name"].count())
```

These functions help us analyse datasets without writing loops.

## 11. Complete Example – Student Marks Analysis

Let's combine the concepts covered above into one program.

```python
import pandas as pd

# Create student data
data = {
    "Name": ["John", "Arif", "Jasmin", "Rohan", "Kunal"],
    "Marks": [90, 89, 94, 67, 35]
}

# Create DataFrame
data_frame = pd.DataFrame(data)

print("All Data")
print(data_frame)
print("-----------\n")

# Find students scoring 90 or above
print("Students scoring 90 or above")

data_frame_toppers = data_frame[data_frame["Marks"] >= 90]

print(data_frame_toppers)
print("-----------\n")

# Add Passed column
data_frame["Passed"] = data_frame["Marks"] >= 40

print("Updated Data with Passed Column")
print(data_frame)
print("-----------\n")

# Calculate statistics
print("Average Marks:", data_frame["Marks"].mean())

print("Highest Marks:", data_frame["Marks"].max())

print("Lowest Marks:", data_frame["Marks"].min())

print("Total Students:", len(data_frame))
```

## 12. Important Pandas Functions – Quick Reference

| Function           | Purpose                        |
| ------------------ | ------------------------------ |
| `pd.Series()`      | Creates a Series               |
| `pd.DataFrame()`   | Creates a DataFrame            |
| `df.head()`        | Displays first five rows       |
| `df.tail()`        | Displays last five rows        |
| `df.info()`        | Displays DataFrame information |
| `df.describe()`    | Displays statistical summary   |
| `df.sum()`         | Calculates total               |
| `df.mean()`        | Calculates average             |
| `df.max()`         | Finds maximum                  |
| `df.min()`         | Finds minimum                  |
| `df.sort_values()` | Sorts records                  |
| `df.count()`       | Counts non-null values         |

Here, `df` is simply a commonly used variable name representing a DataFrame.

---

# 13. Student Practice Exercise

## Exercise: E-commerce Product Analysis

An online store maintains a list of products and their prices.

Create a Pandas DataFrame using the following data:

```python
data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Printer"],
    "Price": [50000, 500, 1500, 12000, 8000]
}
```

Perform the following tasks:

1. Create a DataFrame using the given dictionary.
2. Display all product records.
3. Display products costing more than ₹5,000.
4. Add a new column called `Expensive` which should contain `True` if the product price is above ₹10,000, otherwise `False`.
5. Display the highest product price.
6. Calculate the average product price.
7. Sort products by price in descending order.

### Bonus Challenge

Add another column called `Discounted_Price` that calculates the product price after applying a 10% discount.

---

# 14. Key Takeaways

1. Pandas is a Python library used for data manipulation and analysis.
2. Pandas provides two main data structures: Series and DataFrame.
3. A Series is one-dimensional, while a DataFrame is two-dimensional.
4. `pd.DataFrame()` creates a DataFrame.
5. DataFrames organize data into rows and columns.
6. We can filter records using conditions.
7. We can add new columns using simple assignments.
8. Pandas provides built-in functions for sorting and statistical analysis.

**Remember:**

- Python Lists – General-purpose collections.
- NumPy Arrays – Numerical computations.
- Pandas DataFrames – Structured data analysis.
