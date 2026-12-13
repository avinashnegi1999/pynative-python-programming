# ========question========
# Exercise 10. Center-aligned text
#
# Practice Problem: Display a string centered within a 40-character field, using hyphens (-) as the padding character.
#
# Given Input: Text: “REPORT SUMMARY”
#
# Expected Output:
#
# -------------REPORT SUMMARY-------------
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

# Center-align text within a 40-character field using hyphens.

text = "REPORT SUMMARY"

print(text.center(40, "-"))  # Syntax: string.center(width, fillchar)
