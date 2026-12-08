# PYTHON PROGRAMMING – MOCK ASSESSMENT SOLUTIONS

## PROGRAM 1 – BASIC PYTHON PROGRAMMING

**Topic:** Lists, Loops and Conditional Statements

### Question: Grocery Shopping Analysis

**Solution:**

```python
products = ["Rice", "Sugar", "Milk", "Oil", "Bread"]

prices = [60, 45, 30, 150, 40]

# Display all products and their prices
print("GROCERY PRODUCT LIST")
print("--------------------")

for i in range(len(products)):
    print(products[i], "Rs.", prices[i])

# Calculate total cost
total_cost = sum(prices)

print("\nTotal Grocery Cost: Rs.", total_cost)

# Find the cheapest product
min_price = min(prices)
min_index = prices.index(min_price)

print("\nCheapest Product:", products[min_index])
print("Price: Rs.", min_price)

# Count products costing more than Rs. 50
count = 0

for price in prices:
    if price > 50:
        count = count + 1

print("\nProducts costing more than Rs. 50:", count)
```

### Explanation

1. Two lists are created: one for product names and another for prices.
2. A `for` loop with `range()` displays each product and its corresponding price.
3. `sum()` calculates the total cost.
4. `min()` finds the lowest price.
5. `index()` finds the position of the cheapest product.
6. A `for` loop and `if` condition count products costing more than ₹50.

**Expected Output:**

```text
GROCERY PRODUCT LIST
--------------------
Rice Rs. 60
Sugar Rs. 45
Milk Rs. 30
Oil Rs. 150
Bread Rs. 40

Total Grocery Cost: Rs. 325

Cheapest Product: Milk
Price: Rs. 30

Products costing more than Rs. 50: 2
```

---

## PROGRAM 2 – ADVANCED PYTHON PROGRAMMING

**Topic:** Sets and Set Operations

### Question: Student Activity Analysis

**Solution:**

```python
music = {"Amit", "Rahul", "Sara", "Neha", "John"}

dance = {"Sara", "Neha", "Priya", "David", "John"}

# Display Music participants
print("MUSIC PARTICIPANTS")
print(music)

# Display Dance participants
print("\nDANCE PARTICIPANTS")
print(dance)

# Students participating in both activities
both = music.intersection(dance)

print("\nPARTICIPATING IN BOTH ACTIVITIES")
print(both)

# Students participating only in Dance
dance_only = dance.difference(music)

print("\nPARTICIPATING ONLY IN DANCE")
print(dance_only)

# Total unique participants
all_students = music.union(dance)

print("\nTOTAL UNIQUE PARTICIPANTS")
print(len(all_students))
```

### Explanation

1. Two Sets are created: `music` and `dance`.
2. `intersection()` finds students who participate in both activities.
3. `difference()` finds students who participate only in Dance.
4. `union()` combines both Sets and removes duplicate names.
5. `len()` calculates the total number of unique students.

**Important Set Operations:**

| Operation | Symbol | Purpose |
|---|---|---|
| Union | `\|` | Combines two Sets |
| Intersection | `&` | Finds common elements |
| Difference | `-` | Finds elements in the first Set but not the second |

**Expected Output (order may vary):**

```text
MUSIC PARTICIPANTS
{'Amit', 'Rahul', 'Sara', 'Neha', 'John'}

DANCE PARTICIPANTS
{'Sara', 'Neha', 'Priya', 'David', 'John'}

PARTICIPATING IN BOTH ACTIVITIES
{'Sara', 'Neha', 'John'}

PARTICIPATING ONLY IN DANCE
{'Priya', 'David'}

TOTAL UNIQUE PARTICIPANTS
7
```

**Note:** Sets are unordered collections. Therefore, the order of names displayed may differ from the sample output.

---

## PROGRAM 3 – DATA ANALYTICS USING PANDAS

**Topic:** Reading CSV Data and Performing Analysis

### Question: Employee Salary Analysis

**Step 1: Create the CSV File**

Create a file named `employee_data.csv` with the following contents:

```csv
Employee_ID,Name,Department,Salary_INR,City
E101,Rahul,IT,45000,Bengaluru
E102,Ayesha,HR,35000,Mangalore
E103,John,IT,55000,Bengaluru
E104,Priya,Sales,40000,Mumbai
E105,Arif,HR,30000,Mangalore
E106,Sara,IT,60000,Hyderabad
E107,David,Sales,45000,Mumbai
E108,Neha,HR,38000,Bengaluru
E109,Amit,IT,50000,Hyderabad
E110,Farah,Sales,42000,Mumbai
```

Upload this file to Google Colab using the Files panel.

### Step 2: Write the Python Program

```python
import pandas

# Read CSV file
employee_data = pandas.read_csv("employee_data.csv")

# Create DataFrame
employee_df = pandas.DataFrame(employee_data)

# Display all employee records
print("ALL EMPLOYEE RECORDS")
print(employee_df)

# Analysis 1 - Total Salary Expenditure
total_salary = employee_df["Salary_INR"].sum()

print("\nTOTAL SALARY EXPENDITURE")
print("Rs.", total_salary)

# Analysis 2 - Department-wise Salary
department_salary = employee_df.groupby("Department")["Salary_INR"].sum()

print("\nDEPARTMENT-WISE SALARY")
print(department_salary.sort_values(ascending=False))

# Analysis 3 - Average Salary by Department
average_salary = employee_df.groupby("Department")["Salary_INR"].mean()

print("\nAVERAGE SALARY BY DEPARTMENT")
print(average_salary.round(2))

# Analysis 4 - Employees in Each City
city_employees = employee_df["City"].value_counts()

print("\nNUMBER OF EMPLOYEES IN EACH CITY")
print(city_employees)
```

### Explanation

**Step 1: Import Pandas**

```python
import pandas
```

Imports the Pandas library for data analysis.

**Step 2: Read CSV File**

```python
employee_data = pandas.read_csv("employee_data.csv")
```

Reads the CSV file and stores its data.

**Step 3: Create DataFrame**

```python
employee_df = pandas.DataFrame(employee_data)
```

Creates a DataFrame containing rows and columns.

**Step 4: Calculate Total Salary**

```python
total_salary = employee_df["Salary_INR"].sum()
```

Selects the Salary column and calculates the total salary expenditure.

**Step 5: Department-wise Salary**

```python
department_salary = employee_df.groupby("Department")["Salary_INR"].sum()
```

Groups employees by department and calculates the total salary for each department.

**Step 6: Sort Department-wise Salary**

```python
department_salary.sort_values(ascending=False)
```

Displays departments from highest salary expenditure to lowest.

**Step 7: Calculate Average Salary**

```python
average_salary = employee_df.groupby("Department")["Salary_INR"].mean()
```

Calculates the average salary for each department.

**Step 8: Count Employees by City**

```python
city_employees = employee_df["City"].value_counts()
```

Counts the number of employees in each city.

### Expected Results

**1. Total Salary Expenditure**

```text
Rs. 440000
```

**2. Department-wise Salary**

```text
IT       210000
Sales    127000
HR       103000
```

**3. Average Salary by Department**

```text
IT       52500.00
Sales    42333.33
HR       34333.33
```

**4. Number of Employees in Each City**

```text
Bengaluru    3
Mumbai       3
Mangalore    2
Hyderabad    2
```

---

## QUICK REVISION – IMPORTANT FUNCTIONS

| Python / Pandas Function | Purpose |
|---|---|
| `range()` | Generates a sequence of numbers |
| `len()` | Returns the number of elements |
| `sum()` | Calculates the total |
| `min()` | Finds the smallest value |
| `max()` | Finds the largest value |
| `index()` | Finds the position of an element |
| `intersection()` | Finds common Set elements |
| `difference()` | Finds elements present only in the first Set |
| `union()` | Combines Sets without duplicates |
| `read_csv()` | Reads data from a CSV file |
| `groupby()` | Groups records |
| `sort_values()` | Sorts data |
| `mean()` | Calculates average |
| `value_counts()` | Counts occurrences |

## Final Practice Advice

Students should try the following:

1. First, understand the logic of each program.
2. Run each program in Python or Google Colab.
3. Change the input values and observe the output.
4. Try writing the programs again without referring to the solutions.

**Remember:** Understanding the logic is more important than memorizing the code!