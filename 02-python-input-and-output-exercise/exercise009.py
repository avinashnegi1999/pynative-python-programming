# ========question========
# Exercise 9: Display right-aligned output
#
# Practice Problem: Ask the user for a word and a number.
# Print the word right-aligned in a total field width of 20 characters, followed by the number.
#
# Given Input:
#
# - Word: “Python”
#
# - Number: 3.12
#
# Expected Output:
#
# Python 3.14
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.

# Write your code below.


# revision===========================================================
word = input("Enter the word here: ").capitalize()
number = float(input("Enter the number here: "))

print(f"{word:>20} {number}")
# >20 right-aligns the word within a field of 20 characters.
