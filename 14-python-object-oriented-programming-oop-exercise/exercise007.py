# ========question========
# Exercise 7: Light Class with On/Off State Toggle
#
# Problem Statement: Write a Python program to create a Light class with three methods: turn_on()
# that switches the light on, turn_off() that switches it off, and status()
# that reports whether the light is currently on or off.
#
# Purpose: This exercise models a simple stateful object, where the object remembers and changes
#  its own condition over time. It introduces the concept of state management within a class,
# a pattern found everywhere from UI components and IoT devices to game objects and workflow engines.
#
# Given Input: Create a Light object, call turn_on(), check status(), call turn_off(), and check status() again.
#
# Expected Output:
#
# Light is ON
# Current status: ON
# Light is OFF
# Current status: OFF
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


# revision ------------------------------------------------
class Light:
    def __init__(self):
        self.is_on = False  # here first we set switch to off by default

    def turn_on(self):
        self.is_on = True
        print("Light is ON")

    def turn_off(self):
        self.is_on = False
        print("Light is OFF")

    def status(self):
        if self.is_on:
            return "ON"
        else:
            return "OFF"


light = Light()

light.turn_on()
print(f"Current status: {light.status()}")

light.turn_off()
print(f"Current status: {light.status()}")
