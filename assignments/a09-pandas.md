## Pandas Exercise: E-commerce Product Analysis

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