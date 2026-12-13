# ========question========
# Exercise 15. Tabular output from lists
#
# Practice Problem: You have two lists: names = ["Alice", "Bob", "Charlie"] and scores = [85, 92, 78]. Print these as a table with aligned columns.
#
# Given Input:
#
# - names = ["Alice", "Bob", "Charlie"]
#
# - scores = [85, 92, 78]
#
# Expected Output:
#
# Name       Score
# ----------------
# Alice      85
# Bob        92
# Charlie    78
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

names = ["Alice", "Bob", "Charlie"]
scores = [85, 92, 78]

for i in range(len(names)):
    print(names[i].ljust(10), scores[i])
