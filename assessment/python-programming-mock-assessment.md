# PYTHON PROGRAMMING – MOCK ASSESSMENT


**Purpose:** Practice for the Final Course Programming Test  
**Total Programs:** 3  
**Total Marks:** 60  
**Suggested Duration:** 90 Minutes

## General Instructions

1. Write Python programs for all three questions.
2. Use meaningful variable names.
3. Follow proper Python indentation.
4. Display the output clearly.
5. Do not copy programs directly from your notes.
6. Try to complete all three programs independently.

---

## PROGRAM 1 – BASIC PYTHON PROGRAMMING

**Topics:** Lists, Loops and Conditional Statements  
**Marks:** 20

### Question: Grocery Shopping Analysis

A grocery store maintains a list of products and their prices.

Use the following data:

```python
products = ["Rice", "Sugar", "Milk", "Oil", "Bread"]

prices = [60, 45, 30, 150, 40]
```

Write a Python program to perform the following tasks:

1. Display all products along with their prices.
2. Calculate and display the total cost of all products.
3. Find and display the cheapest product and its price.
4. Count and display the number of products costing more than ₹50.

**Sample Output:**

```text
GROCERY PRODUCT LIST
--------------------
Rice       Rs. 60
Sugar      Rs. 45
Milk       Rs. 30
Oil        Rs. 150
Bread      Rs. 40

Total Grocery Cost: Rs. 325

Cheapest Product: Milk
Price: Rs. 30

Products costing more than Rs. 50: 2
```

---

## PROGRAM 2 – ADVANCED PYTHON PROGRAMMING

**Topic:** Sets and Set Operations  
**Marks:** 20

### Question: Student Activity Analysis

A school organizes two extracurricular activities: Music and Dance.

The following sets contain the names of students participating in each activity.

```python
music = {"Amit", "Rahul", "Sara", "Neha", "John"}

dance = {"Sara", "Neha", "Priya", "David", "John"}
```

Write a Python program to perform the following tasks:

1. Display the students participating in Music.
2. Display the students participating in Dance.
3. Find and display students participating in both activities.
4. Find and display students participating only in Dance.
5. Find and display the total number of unique students participating in either activity.

**Sample Output:**

```text
MUSIC PARTICIPANTS
Amit, Rahul, Sara, Neha, John

DANCE PARTICIPANTS
Sara, Neha, Priya, David, John

PARTICIPATING IN BOTH ACTIVITIES
Sara, Neha, John

PARTICIPATING ONLY IN DANCE
Priya, David

TOTAL UNIQUE PARTICIPANTS
7
```

**Note:** Use Set operations such as Union, Intersection and Difference.

---

## PROGRAM 3 – DATA ANALYTICS USING PANDAS

**Topic:** Reading CSV Data and Performing Analysis  
**Marks:** 20

### Question: Employee Salary Analysis

A company maintains employee salary information in a CSV file named:

`employee_data.csv`

The file contains the following data:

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

Write a Python program using the **Pandas library** to perform the following analyses:

1. Read the CSV file and display all employee records.
2. Calculate and display the total salary expenditure of the company.
3. Calculate the total salary expenditure for each department and display the results from highest to lowest.
4. Find the average salary for each department.
5. Count and display the number of employees in each city.

**Note:** Use Pandas functions such as:

- `read_csv()`
- `sum()`
- `groupby()`
- `sort_values()`
- `mean()`
- `value_counts()`

---

## MARKING SCHEME

| Evaluation Criteria | Marks per Program |
|---|---:|
| Correct program logic | 8 |
| Proper use of Python concepts | 5 |
| Accurate calculations/results | 4 |
| Output formatting and presentation | 3 |
| **Total** | **20** |

**Overall Marks: 60**

---

## Revision Checklist

Before attempting the actual course test, make sure you can:

- [ ] Create and use Python lists.
- [ ] Use `for` loops to process list elements.
- [ ] Use `if` conditions to check values.
- [ ] Find maximum and minimum values.
- [ ] Use Sets and understand Union, Intersection and Difference.
- [ ] Upload CSV files to Google Colab.
- [ ] Read CSV files using Pandas.
- [ ] Calculate totals and averages.
- [ ] Group and sort data using Pandas.
- [ ] Count occurrences using `value_counts()`.

**All the best for your practice!**