# ========question========
# Exercise 5. Accept any three strings from one input() call
#
# Practice Problem: Write a program that takes three names (or any words) from a user in a single input prompt and assigns them to three separate variables.
#
# Given Input: Emma Jessa Kelly
#
# Expected Output:
#
# Name1: Emma
# Name2: Jessa
# Name3: Kelly
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.

names = input("enter the names using spaces: ")

names = names.split()


print(len(names))

for i in range(len(names)):
    cap = names[i].capitalize()
    print(f"Name{i+1}: ", cap)


# # pynative solution ==================================================
# # Taking multiple inputs in one go
# str1, str2, str3 = input("Enter three names: ").split()

# print('Name1:', str1)
# print('Name2:', str2)
# print('Name3:', str3)
