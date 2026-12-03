import pandas as pd

# Store the source records as lists under named columns.
data = {
    "Name":["John","Arif","Jasmin","Rohan","Kunal"],
    "Marks":[90,89,94,67,35]
}

# Convert the dictionary into a Pandas DataFrame, with each key as a column.
data_frame = pd.DataFrame(data)
print("All Data")
print(data_frame)
print("-----------\n")

# Filter for students whose Marks value is at least 90.
# The comparison creates a True/False Series that is used as row selection.
print("Students scoring greater than 90")
data_frame_toppers = data_frame[data_frame["Marks"] >= 90]
print(data_frame_toppers)
print("-----------\n")

# Add a calculated column that marks whether each student's marks are 40 or higher.
data_frame["HasPassed"] = data_frame["Marks"] >= 40
print("Updated Data with new Column 'Passed'")
print(data_frame)
print("-----------\n")