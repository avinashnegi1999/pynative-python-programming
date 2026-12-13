# ========question========
# Exercise 40. Introduction to Classes (OOP)
#
# Define a Car class holding make, model, and year. Give it a start_engine() method that announces which car has started.
#
# Given Input: Make: “Toyota”, Model: “Camry”, Year: 2022
#
# Expected Output: The 2022 Toyota Camry's engine is now running!


# ========hints========
# An initializer stores instance attributes; methods access them through self.


# Write your code below.


# revision ==================================================================
# CLASS:
# A class is a blueprint for creating objects.
# It defines the attributes (data) and methods (behaviour) of objects.
class Car:

    # CONSTRUCTOR (__init__):
    # Automatically executes when a new object is created.
    # Used to initialize the object's attributes.
    # self refers to the current object.
    def __init__(self, make, model, year):

        # ATTRIBUTES:
        # Store information specific to each object.
        # self.make, self.model and self.year belong to the object.
        self.make = make
        self.model = model
        self.year = year

    # METHOD:
    # A function defined inside a class.
    # Methods define what an object can do.
    def start_engine(self):

        # Access the object's attributes using self.
        print(f"The {self.year} {self.make} {self.model}'s engine is now running!")


# OBJECT CREATION:
# Create an instance of the Car class.
# The arguments are passed to the __init__() constructor.
my_car = Car("Toyota", "Camry", 2022)

# METHOD CALL:
# Call the start_engine() method using the object.
# Python automatically passes my_car as self.
my_car.start_engine()


# OUTPUT:
# The 2022 Toyota Camry's engine is now running!
