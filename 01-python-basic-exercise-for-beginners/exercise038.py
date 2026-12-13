# ========question========
# Exercise 38. File Creation and Basic I/O
#
# Create notes.txt, write the three example lines on separate lines, then read and display the file.
#
# Given Input: Lines to write:
#
# - “Hello, this is my first note.”
#
# - “Python file handling is simple.”
#
# - “End of file.”
#
# Expected Output:
#
# notes.txt
#
# Hello, this is my first note.
# Python file handling is simple.
# End of file.


# ========hints========
# Use a context manager for files and include line breaks. Write mode replaces existing contents.


# Write your code below.


# revision ============================================================

from pathlib import Path

# Get the directory where the current Python script is located
file_path = Path(__file__).parent / "notes.txt"

# Part 1: Writing to the file
# "w" mode creates the file if it doesn't exist or overwrites existing content
with open(file_path, "w") as file:
    file.write("Hello, this is my first note.\n")
    file.write("Python file handling is simple.\n")
    file.write("End of file.\n")

# Part 2: Reading from the file
# "r" mode opens the file for reading
with open(file_path, "r") as file:
    content = file.read()
    print(content)
