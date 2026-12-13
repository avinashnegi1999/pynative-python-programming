# ========question========
# Exercise 8. Percentage display
#
# Practice Problem: Ask the user for a numerator and a denominator. Calculate the percentage (numerator/denominator * 100) and display it with exactly two decimal places followed by a percent sign.
#
# Given Input:
#
# - Numerator: 22
#
# - Denominator: 29
#
# Expected Output: The result is: 75.86%
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.


num = 22
den = 29

result = (num / den) * 100
print(f"{result:.2f}", "%")
