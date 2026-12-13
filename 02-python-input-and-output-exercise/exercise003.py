# ========question========
# Exercise 3. Convert decimal number to octal
#
# Practice Problem: Accept an integer from the user and display it as an octal number (Base 8).
#
# Given Input: Decimal: 8
#
# Expected Output:
#
# The octal number of decimal number 8 is 10
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

num = int(input("Enter the decimal number: "))

original_num = num  # Save the original number
octal = []  # Create an empty list to store remainders

while num > 0:
    remainder = num % 8  # Get the remainder after dividing by 8
    octal.append(remainder)  # Store the remainder in the list

    num = num // 8  # Update num with the quotient for the next iteration

octal.reverse()  # Reverse the list because remainders are collected backwards

octal_number = ""  # Create an empty string

for i in octal:
    octal_number += str(i)  # Convert each list element to a string and concatenate

print(f"The octal number of decimal number {original_num} is {octal_number}")


# #pynative solution=========================================
# num = 8
# # Using %o to format the integer as octal
# print('%o' % num)
