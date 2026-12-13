# ========question========
# Exercise 9: Temperature Class with Unit Converters
#
# Problem Statement: Write a Python program to create a Temperature class that stores a temperature in Celsius.
# Add two methods: to_fahrenheit() that converts and returns the value in Fahrenheit, and to_kelvin()
# that converts and returns the value in Kelvin.
#
# Purpose: This exercise demonstrates how a class can act as a data container with built-in conversion logic.
#  It reinforces writing multiple methods that all operate on the same instance attribute, and applies
# straightforward mathematical formulas in a practical scientific context.
#
# Given Input: t = Temperature(100)
#
# Expected Output:
#
# Celsius: 100
# Fahrenheit: 212.0
# Kelvin: 373.15
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    def to_fahrenheit(self):
        fahrenheit = (self.celsius * 9 / 5) + 32
        return fahrenheit

    def to_kelvin(self):
        kelvin = self.celsius + 273.15
        return kelvin


t = Temperature(100)

print(f"Celsius: {t.celsius}")
print(f"Fahrenheit: {t.to_fahrenheit()}")
print(f"Kelvin: {t.to_kelvin()}")
