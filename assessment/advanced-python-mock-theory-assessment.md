# ADVANCED PYTHON – MOCK THEORY ASSESSMENT

**Total Questions:** 20  
**Total Marks:** 100  
**Marks per Question:** 5  
**Duration:** 20 Minutes  
**Passing Marks:** 50 (50%)

## Instructions

1. This assessment contains 20 multiple-choice questions.
2. Each question carries 5 marks.
3. Select only ONE correct answer for each question.
4. There is no negative marking.
5. Attempt all questions.

---

## Section 1 – Python Fundamentals

**Q1. What is the output of the following code?**

```python
x = 15

if x > 10:
    print("A")
else:
    print("B")
```

A. A  
B. B  
C. Both A and B  
D. No output

**Q2. What is the output of the following code?**

```python
for i in range(2, 6):
    print(i, end=" ")
```

A. 2 3 4 5 6  
B. 1 2 3 4 5  
C. 2 3 4 5  
D. 3 4 5 6

**Q3. What is the output?**

```python
numbers = [10, 20, 30]
numbers.append(50)
numbers.remove(20)

print(numbers)
```

A. [10, 20, 30, 50]  
B. [10, 30, 50]  
C. [10, 20, 50]  
D. [20, 30, 50]

**Q4. What does the expression `numbers[1:3]` return when `numbers = [10, 20, 30, 40, 50]`?**

A. [10, 20, 30]  
B. [20, 30]  
C. [20, 30, 40]  
D. [30, 40]

**Q5. What is the output?**

```python
text = "Python Programming"

print(text.lower())
```

A. PYTHON PROGRAMMING  
B. Python Programming  
C. python programming  
D. Python programming

---

## Section 2 – Functions and Data Structures

**Q6. What is the output of the following code?**

```python
def multiply(a, b):
    return a * b

print(multiply(4, 5))
```

A. 9  
B. 20  
C. 45  
D. None

**Q7. What is the output?**

```python
def calculate(a, b=10):
    return a + b

print(calculate(5))
```

A. 5  
B. 10  
C. 15  
D. Error

**Q8. Which statement about Python tuples is correct?**

A. Tuples use curly braces by default.  
B. Tuples are immutable sequences.  
C. Tuples are mutable sequences.  
D. Tuples cannot contain strings.

**Q9. What is the output?**

```python
student = {"name": "Arif", "marks": 85}

print(student["name"])
```

A. marks  
B. 85  
C. Arif  
D. name

**Q10. Which dictionary method is used to return all the values stored in a dictionary?**

A. `keys()`  
B. `items()`  
C. `values()`  
D. `getkeys()`

**Q11. What is the output?**

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))
```

A. {1, 2, 3, 4}  
B. {3, 4}  
C. {5, 6}  
D. {1, 2, 3, 4, 5, 6}

---

## Section 3 – Exceptions, File Handling and Modules

**Q12. Which exception is raised when a program tries to access a list index that does not exist?**

A. ValueError  
B. IndexError  
C. KeyError  
D. TypeError

**Q13. Which keyword is used to handle exceptions in Python?**

A. catch  
B. error  
C. except  
D. handle

**Q14. Which file mode is used to open a file for reading?**

A. "w"  
B. "a"  
C. "r"  
D. "x"

**Q15. Which method is used to read the entire contents of a text file?**

A. `read()`  
B. `write()`  
C. `append()`  
D. `open()`

**Q16. Which keyword is used to import a module in Python?**

A. include  
B. using  
C. import  
D. require

---

## Section 4 – NumPy and Pandas

**Q17. Which function is used to create a NumPy array?**

A. `np.list()`  
B. `np.array()`  
C. `np.create()`  
D. `np.data()`

**Q18. What will be the output of the following code?**

```python
import numpy as np

numbers = np.array([5, 10, 15])

print(numbers * 2)
```

A. [5, 10, 15, 5, 10, 15]  
B. [10, 20, 30]  
C. [7, 12, 17]  
D. Error

**Q19. Which Pandas function is used to display the first five rows of a DataFrame by default?**

A. `tail()`  
B. `show()`  
C. `head()`  
D. `first()`

**Q20. Which Pandas function is used to count the occurrences of each unique value in a column?**

A. `sum()`  
B. `groupby()`  
C. `sort_values()`  
D. `value_counts()`

---

**End of Mock Test**

*Review your answers before submitting. Good luck!*

---

# Correct Answers with Explanations

## Section 1 – Python Fundamentals

### Q1. What is the output of the following code?

```python
x = 15

if x > 10:
    print("A")
else:
    print("B")
```

**Correct Answer: A. A**

**Explanation:** The condition `x > 10` is True because 15 is greater than 10. Therefore, the `if` block executes and prints `A`.

### Q2. What is the output of the following code?

```python
for i in range(2, 6):
    print(i, end=" ")
```

**Correct Answer: C. 2 3 4 5**

**Explanation:** `range(2, 6)` generates numbers starting from 2 and ending before 6. Therefore, the numbers are 2, 3, 4 and 5.

### Q3. What is the output?

```python
numbers = [10, 20, 30]
numbers.append(50)
numbers.remove(20)

print(numbers)
```

**Correct Answer: B. [10, 30, 50]**

**Explanation:**
- `append(50)` adds 50 to the end of the list.
- `remove(20)` removes the value 20.
- The final list is `[10, 30, 50]`.

### Q4. What does the expression `numbers[1:3]` return when `numbers = [10, 20, 30, 40, 50]`?

**Correct Answer: B. [20, 30]**

**Explanation:** List slicing uses the format `list[start:end]`. The starting index is included, but the ending index is excluded.

Here, index 1 contains 20 and index 2 contains 30. Index 3 is excluded.

### Q5. What is the output?

```python
text = "Python Programming"

print(text.lower())
```

**Correct Answer: C. python programming**

**Explanation:** The `lower()` string method converts all uppercase letters into lowercase letters.

---

## Section 2 – Functions and Data Structures

### Q6. What is the output of the following code?

```python
def multiply(a, b):
    return a * b

print(multiply(4, 5))
```

**Correct Answer: B. 20**

**Explanation:** The function receives 4 and 5 as arguments. It multiplies them and returns 20.

### Q7. What is the output?

```python
def calculate(a, b=10):
    return a + b

print(calculate(5))
```

**Correct Answer: C. 15**

**Explanation:** The function has a default value of 10 for parameter `b`. Since only one argument (5) is supplied, Python uses 10 for `b`.

Calculation: 5 + 10 = 15.

### Q8. Which statement about Python tuples is correct?

**Correct Answer: B. Tuples are immutable sequences.**

**Explanation:** Immutable means that the elements of a tuple cannot be changed after the tuple is created.

Example:

```python
numbers = (10, 20, 30)
```

You cannot directly change `numbers[0]` to another value.

### Q9. What is the output?

```python
student = {"name": "Arif", "marks": 85}

print(student["name"])
```

**Correct Answer: C. Arif**

**Explanation:** A dictionary stores data as key-value pairs. The key `"name"` has the value `"Arif"`. Using `student["name"]` retrieves that value.

### Q10. Which dictionary method is used to return all the values stored in a dictionary?

**Correct Answer: C. `values()`**

**Explanation:** The `values()` method returns all values from a dictionary.

Example:

```python
student = {"name": "Arif", "marks": 85}

print(student.values())
```

Output:

```text
dict_values(['Arif', 85])
```

### Q11. What is the output?

```python
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(set1.union(set2))
```

**Correct Answer: D. {1, 2, 3, 4, 5, 6}**

**Explanation:** The `union()` method combines elements from both sets. Duplicate elements are included only once because sets do not allow duplicates.

---

## Section 3 – Exceptions, File Handling and Modules

### Q12. Which exception is raised when a program tries to access a list index that does not exist?

**Correct Answer: B. IndexError**

**Explanation:** `IndexError` occurs when we try to access an invalid list index.

Example:

```python
numbers = [10, 20, 30]

print(numbers[5])
```

The list has only three elements, with indexes 0, 1 and 2. Accessing index 5 raises an `IndexError`.

### Q13. Which keyword is used to handle exceptions in Python?

**Correct Answer: C. `except`**

**Explanation:** The `except` block handles exceptions that occur inside a `try` block.

Example:

```python
try:
    number = int("Hello")
except ValueError:
    print("Invalid input")
```

If converting `"Hello"` to an integer raises a `ValueError`, the `except` block handles it.

### Q14. Which file mode is used to open a file for reading?

**Correct Answer: C. "r"**

**Explanation:** The `"r"` mode opens a file for reading.

Common file modes:

- `"r"` – Read
- `"w"` – Write (creates or overwrites a file)
- `"a"` – Append
- `"x"` – Create a new file

### Q15. Which method is used to read the entire contents of a text file?

**Correct Answer: A. `read()`**

**Explanation:** The `read()` method reads the contents of a file and returns them as a string.

Example:

```python
file = open("sample.txt", "r")

content = file.read()
print(content)

file.close()
```

### Q16. Which keyword is used to import a module in Python?

**Correct Answer: C. `import`**

**Explanation:** The `import` keyword allows us to use code and functions available in another Python module.

Example:

```python
import math

print(math.sqrt(25))
```

Output:

```text
5.0
```

---

## Section 4 – NumPy and Pandas

### Q17. Which function is used to create a NumPy array?

**Correct Answer: B. `np.array()`**

**Explanation:** The `array()` function creates a NumPy array from a Python list or another sequence.

Example:

```python
import numpy as np

numbers = np.array([10, 20, 30])

print(numbers)
```

Output:

```text
[10 20 30]
```

### Q18. What will be the output of the following code?

```python
import numpy as np

numbers = np.array([5, 10, 15])

print(numbers * 2)
```

**Correct Answer: B. [10, 20, 30]**

**Explanation:** NumPy supports element-wise arithmetic operations. Multiplying an array by 2 multiplies every element by 2.

Calculation:
- 5 × 2 = 10
- 10 × 2 = 20
- 15 × 2 = 30

### Q19. Which Pandas function is used to display the first five rows of a DataFrame by default?

**Correct Answer: C. `head()`**

**Explanation:** The `head()` method displays the first five rows of a DataFrame by default.

Example:

```python
import pandas as pd

data = {
    "Name": ["Arif", "Sara", "John"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)

print(df.head())
```

You can also specify the number of rows:

```python
print(df.head(2))
```

This displays the first two rows.

### Q20. Which Pandas function is used to count the occurrences of each unique value in a column?

**Correct Answer: D. `value_counts()`**

**Explanation:** The `value_counts()` method counts how many times each unique value appears in a Pandas Series or DataFrame column.

Example:

```python
import pandas as pd

payment = pd.Series(["UPI", "Cash", "UPI", "Card", "Cash"])

print(payment.value_counts())
```

Output:

```text
UPI     2
Cash    2
Card    1
```

---

## Final Answer Key

| Question | Answer | Question | Answer |
|---:|:---:|---:|:---:|
| 1 | A | 11 | D |
| 2 | C | 12 | B |
| 3 | B | 13 | C |
| 4 | B | 14 | C |
| 5 | C | 15 | A |
| 6 | B | 16 | C |
| 7 | C | 17 | B |
| 8 | B | 18 | B |
| 9 | C | 19 | C |
| 10 | C | 20 | D |

**Scoring:** Each correct answer carries 5 marks. Total: 100 marks.