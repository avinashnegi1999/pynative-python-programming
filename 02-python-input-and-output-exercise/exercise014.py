# ========question========
# Exercise 14: Accept a list of 5 float numbers
#
# Practice Problem: Write a program that accepts 5 float numbers as input from the user and stores them in a list.
#
# Given Input: Numbers: 78.6, 78.6, 85.3, 1.2, 3.5
#
# Expected Output: [78.6, 78.6, 85.3, 1.2, 3.5]
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

numbers = input("Enter the numbers: ")

list_numbers = []

numbers = numbers.replace(",", "")  # Remove commas: "78.6 78.6 85.3 1.2 3.5"

numbers = numbers.split()  # Split into individual strings.

for i in numbers:
    list_numbers.append(float(i))  # Convert each string into a float.

print(list_numbers)
