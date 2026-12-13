# ========question========
# Exercise 10: Notebook Class with Add & Display Notes
#
# Problem Statement: Write a Python program to create a Notebook class that maintains an internal list of notes.
# Add an add_note(note) method that appends a new note to the list, and a show_notes()
# method that prints all stored notes.
#
# Purpose: This exercise shows how a class can manage a growing collection of data over its lifetime.
#  It practices initializing a mutable data structure inside __init__ and writing methods that both modify and
# read that structure, a pattern that appears in todo lists, message queues, logs, and many other applications.
#
# Given Input: Add three notes: "Buy groceries", "Read a book", "Call the doctor".
#
# Expected Output:
#
# 1. Buy groceries
# 2. Read a book
# 3. Call the doctor
#
# Source: https://pynative.com/python-object-oriented-programming-oop-exercise/


# ========hints========
# Decide which values belong to each instance and which behavior belongs in methods.


# Write your code below.


class Notebook:
    def __init__(self, notes):
        self.note = notes

    def to_add_note(self, add_note):
        self.note.append(add_note)
        return self.note

    def to_show_notes(self):
        count = 0
        for x in self.note:
            count += 1
            print(f"{count}. {x}")


n = Notebook([])
n.to_add_note("Buy groceries")
n.to_add_note("Read a book")
n.to_add_note("Call the doctor")

n.to_show_notes()


# # ----------------------------------pynative solution ----------------------------------------
# class Notebook:
#     def __init__(self):
#         self.notes = []

#     def add_note(self, note):
#         self.notes.append(note)

#     def show_notes(self):
#         for i, note in enumerate(self.notes, start=1):
#             print(f"{i}. {note}")

# nb = Notebook()
# nb.add_note("Buy groceries")
# nb.add_note("Read a book")
# nb.add_note("Call the doctor")
# nb.show_notes()
