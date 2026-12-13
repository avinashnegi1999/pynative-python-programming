# ========question========
# Exercise 11: Padding with zeros
#
# Practice Problem: Ask the user for a number. Print this number padded with leading zeros so the total width is exactly 5 digits.
#
# Given Input: Number: 42
#
# Expected Output: 00042
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

# revesion=====================================================
text = "42"


print(text.ljust(5, "-"))  # 42---
print(text.rjust(5, "-"))  # ---42
print(text.center(5, "-"))  # -42--
print(text.zfill(5))  # 00042
