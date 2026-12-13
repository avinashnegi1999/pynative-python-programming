# ========question========
# Exercise 12: Format variables using string.format() method
#
# Practice Problem: Given three variables quantity = 3, totalMoney = 450, and price = 150,
# use the format() method to print a sentence that neatly displays these values.
#
# Given Input: quantity = 3, totalMoney = 450, price = 150
#
# Expected Output:
#
# I have 450 dollars so I can buy 3 football for 150.00 dollars.
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.


# revision==================================================
quantity = 3
totalMoney = 450
price = 150
statement = "I have {1} dollars so I can buy {0} football for {2:.2f} dollars."

print(statement.format(quantity, totalMoney, price))
