# ========question========
# Exercise 3: Rectangle Class with Area & Perimeter
#
# Problem Statement: Write a Python program to create a Rectangle class with length and width as instance attributes,
#  and two methods: area() that returns the area and perimeter() that returns the perimeter.
#
# Purpose: Learn how to add instance methods to a class. Methods allow objects to perform operations using their own data,
#  which is a key principle of encapsulation in OOP.
#  Calculating geometric properties is a clean,
#  practical context for understanding how self connects methods to instance data.
#
# Given Input: rect = Rectangle(10, 4)
#
# Expected Output: Area = 40 and Perimeter = 28
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


# Class: Blueprint for creating Rectangle objects
class Rectangle:

    # Constructor: Initialises instance attributes
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Instance methods
    def area(self):
        return round(self.length * self.width, 2)

    def perimeter(self):
        return round(2 * (self.length + self.width), 2)

    def is_square(self):
        return self.length == self.width


# Creating objects
rect = Rectangle(10, 4)
rect2 = Rectangle(10, 10)

# Calling methods
print(f"Area = {rect.area()}")
print(f"Perimeter = {rect.perimeter()}")
print(f"Is square? {rect.is_square()}")
print(f"Is square? {rect2.is_square()}")





# #-------------------------pynative solution----------------------------
# class Rectangle:
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)

# rect = Rectangle(10, 4)
# print("Area =", rect.area())
# print("Perimeter =", rect.perimeter())