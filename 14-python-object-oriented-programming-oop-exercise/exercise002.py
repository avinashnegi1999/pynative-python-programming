# ========question========
# Exercise 2: Vehicle Class with Instance Attributes
#
# Problem Statement: Write a Python program to create a Vehicle class with two instance attributes:
#  max_speed and mileage. Create an object of the class and print both attributes.
#
# Purpose: Learn to define instance attributes using the __init__ constructor method.
# Instance attributes are unique to each object,
# meaning different Vehicle objects can hold different values for speed and mileage.
# This is a foundational concept in object-oriented programming.
#
# Given Input: vehicle1 = Vehicle("Tesla Model S", 250, 18)
#
# Expected Output: Vehicle Name: Tesla Model S, Speed: 250, Mileage: 18
#
# - Instance variables in Python
#
# - Python Instance Methods
#
# - Constructors in Python
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


class Vehicle:
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

    def display_info(self):
        return f"Vehicle Name: {self.name}, Speed: {self.max_speed}, Mileage: {self.mileage}"


vehicle1 = Vehicle("Tesla Model S", 250, 18)

print(vehicle1.display_info())






# # -----------------------pynative solution--------------------------------------
# class Vehicle:
#     def __init__(self, name, max_speed, mileage):
#         self.name = name
#         self.max_speed = max_speed
#         self.mileage = mileage

# vehicle1 = Vehicle("Tesla Model S", 250, 18)
# print(f"Vehicle Name: {vehicle1.name}, Speed: {vehicle1.max_speed}, Mileage: {vehicle1.mileage}")