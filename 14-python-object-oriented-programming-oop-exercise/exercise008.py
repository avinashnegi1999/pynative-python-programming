# ========question========
# Exercise 8: User Class with Password Validation
#
# Problem Statement: Write a Python program to create a User class that stores a username and a password.
# Add a check_password(input_password) method that returns True if the input matches the stored password,
# and False otherwise.
#
# Purpose: This exercise introduces the idea of controlled access to sensitive data inside a class.
# Rather than exposing the password directly, the class provides a dedicated method to verify it.
# This pattern reflects a core principle of encapsulation in OOP, where internal data is protected and
# accessed only through defined interfaces.
#
# Given Input: u1 = User("alice", "secure123")
#
# Expected Output:
#
# True
# False
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Consider the required character groups and whether secure randomness is necessary.


# Write your code below.


class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def input_password(self, input_password):
        if self.password == input_password:
            return True
        else:
            return False


u1 = User("alice", "secure123")
User_input_password = input("enter your password: ")


print(u1.input_password(User_input_password))

print(f"{u1.username}  your password is {u1.input_password(User_input_password)}")
