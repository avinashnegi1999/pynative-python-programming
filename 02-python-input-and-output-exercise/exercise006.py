# ========question========
# Exercise 6. Hexadecimal representation
#
# Practice Problem: Accept an integer and display its value in hexadecimal format (Base 16).
#
# Given Input: Decimal Number: 255
#
# Expected Output: The hexadecimal value is ff
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

num = int(input("Enter the decimal number: "))

print(hex(num)[2:])
