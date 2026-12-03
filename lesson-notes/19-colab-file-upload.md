# Tutorial: Uploading a CSV File in Google Colab

## 1. Introduction

Google Colab is an online platform where we can write and execute Python programs without installing Python on our computers.

In our Pandas tutorial, we are using a CSV file named `sample_sales_data.csv`.

Before executing our Python program, we need to upload this CSV file to Google Colab.

Let's learn how to do it step by step.

## 2. Open Google Colab

1. Open your web browser.
2. Visit https://colab.research.google.com/
3. Sign in using your Google account.
4. Click **New Notebook** to create a new Python notebook.

## 3. Upload the CSV File

There are two simple ways to upload a CSV file.

### Method 1: Using the Files Panel (Recommended)

**Step 1:** Open your Google Colab notebook.

**Step 2:** Look at the left side of the screen and click the **Files** icon (folder symbol).

**Step 3:** Click the **Upload to session storage** icon.

**Step 4:** Select `sample_sales_data.csv` from your computer.

**Step 5:** Wait for the upload to complete.

You should now see `sample_sales_data.csv` in the Files panel.

## 4. Read the Uploaded CSV File Using Pandas

Once the file is uploaded, execute the following Python code in a Colab code cell:

```python
import pandas

sales_data = pandas.read_csv("sample_sales_data.csv")

print(sales_data)
```

**Explanation:**

- `import pandas` imports the Pandas library.
- `pandas.read_csv()` reads the uploaded CSV file.
- `print(sales_data)` displays the contents of the file.

If the upload is successful, you should see your sales records displayed below the code cell.

## 5. Check Whether the CSV File Was Uploaded

You can use the following code to display the files available in the current Colab session:

```python
import os

print(os.listdir())
```

You should find `sample_sales_data.csv` in the output.

## 6. Execute the Sales Analysis Program

After successfully uploading the CSV file, you can execute your complete Pandas sales analysis program.

```python
import pandas

sales_data = pandas.read_csv("sample_sales_data.csv")

sales_df = pandas.DataFrame(sales_data)

# Analysis 1 - Total Sales
total_sales = sales_df["Sales_Amount_INR"].sum()
print("Total Sales - Rs", round(total_sales, 2))

# Analysis 2 - Region wise Sale
region_sales = sales_df.groupby("Region")["Sales_Amount_INR"].sum()
print(region_sales.sort_values(ascending=False))

# Analysis 3 - Product wise Quantity Sale
product_sales = sales_df.groupby("Product")["Quantity"].sum()
print(product_sales.sort_values(ascending=False))

# Analysis 4 - Product wise Revenue
product_revenue = sales_df.groupby("Product")["Sales_Amount_INR"].sum()
print(product_revenue.sort_values(ascending=False))

# Analysis 5 - Payment Method Wise
payment_analysis = sales_df["Payment_Method"].value_counts()
print(payment_analysis)
```

## 7. Important: What Happens When Colab Is Disconnected?

When you upload a file using the Files panel, it is stored in the temporary session storage of Google Colab.

This means:

- The uploaded file is available while the current runtime session is active.
- If the runtime is disconnected or reset, the uploaded file may be deleted.
- You may need to upload the CSV file again when you start a new session.

**Remember:** Saving your notebook in Google Drive does not automatically save files uploaded to the temporary Colab session.

## 8. Alternative Method: Upload CSV Using Python Code

You can also upload a CSV file directly using Python code.

Execute this code in a Colab cell:

```python
from google.colab import files

uploaded_files = files.upload()
```

A file selection window will appear.

1. Select `sample_sales_data.csv`.
2. Wait for the upload to complete.
3. Execute the following code:

```python
import pandas

sales_data = pandas.read_csv("sample_sales_data.csv")

print(sales_data)
```

Both upload methods work. For beginners, I recommend using the Files panel because students can visually see the uploaded file.

## 9. Common Errors and Solutions

| Error               | Possible reason           | Solution                                |
| ------------------- | ------------------------- | --------------------------------------- |
| FileNotFoundError   | CSV file was not uploaded | Upload the file again                   |
| Incorrect file name | Filename does not match   | Check the exact filename                |
| KeyError: 'Region'  | Column name is incorrect  | Check the CSV column headings           |
| UnicodeDecodeError  | File encoding issue       | Try `encoding="latin1"` in `read_csv()` |

## 10. Student Practice

Complete the following tasks:

1. Open Google Colab and create a new notebook.
2. Upload `sample_sales_data.csv`.
3. Read the CSV file using Pandas.
4. Display the first five records using `head()`.
5. Display the number of rows and columns using `shape`.
6. Execute all five sales analysis operations from the previous tutorial.

**Congratulations!** You have successfully uploaded a CSV file to Google Colab and performed data analysis using Python Pandas.
