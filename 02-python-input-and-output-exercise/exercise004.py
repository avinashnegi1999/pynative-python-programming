# ========question========
# Exercise 4. Binary representation
#
# Practice Problem: Accept an integer from the user and display its value in binary format (Base 2).
#
# Given Input: Decimal Number: 45
#
# Expected Output:
#
# The binary representation of 45 is 101101
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Each digit contributes according to its position in base two.


# Write your code below.

num = int(input("Enter the decimal number: "))

binary = bin(num)[2:]
# bin() is a built-in Python function that converts an integer into binary.
# [2:] skips the first two characters ('0b').

print(f"The binary representation of {num} is {binary}")
