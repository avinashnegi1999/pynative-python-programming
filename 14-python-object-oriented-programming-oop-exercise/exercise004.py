# ========question========
# Exercise 4: Student Class with Average Grade
#
# Problem Statement: Write a Python program to create a Student class that stores a student’s name and a list of marks.
#  Add a method average() that calculates and returns the average of all marks.
#
# Purpose: This exercise shows how instance attributes can store complex data types such as lists, not just simple values. It also practices combining OOP with list operations and arithmetic, a pattern common in gradebooks, dashboards, and reporting tools.
#
# Given Input: s1 = Student("Alice", [85, 90, 78, 92, 88])
#
# Expected Output: Alice's Average Grade: 86.6
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return round(sum(self.marks) / len(self.marks), 2)


s1 = Student("Alice", [85, 90, 78, 92, 88])

print(f"{s1.name}'s average grade: {s1.average()}")


# # ----------------------pynatve solution ----------------------------
# class Student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def average(self):
#         return sum(self.marks) / len(self.marks)

# s1 = Student("Alice", [85, 90, 78, 92, 88])
# print(f"{s1.name}'s Average Grade: {s1.average()}")
