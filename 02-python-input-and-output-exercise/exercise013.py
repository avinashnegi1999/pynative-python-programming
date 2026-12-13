# ========question========
# Exercise 13. Currency formatting with commas
#
# Practice Problem: Display a large number as currency, including a dollar sign, commas for thousands,
# and two decimal places.
#
# Given Input: Amount: 1250500.7
#
# Expected Output:
#
# Total Balance: $1,250,500.70
#
# Source: https://pynative.com/python-input-and-output-exercise/


# ========hints========
# Work out the input types and required output formatting before processing the values.


# Write your code below.
# ======== Currency formatting with commas using a while loop ========

# ======== Exercise 13: Currency formatting with commas ========
# Goal: Convert 1250500.7 into $1,250,500.70 using a while loop.


# revision ======================================================================
amount = 1250500.7  # Original amount: 1250500.7
print("Original amount:", amount)

number = str(amount)  # Convert float into string: "1250500.7"
print("String conversion:", number)

parts = number.split(".")  # Split at decimal point: ["1250500", "7"]
print("Split parts:", parts)

decimal_part = parts[1]  # Extract decimal part: "7"
integer_part = int(parts[0])  # Extract integer part: 1250500

print("Integer part:", integer_part)
print("Decimal part:", decimal_part)

final_output = ""  # Empty string to build the formatted number.

while integer_part > 0:  # Repeat until all integer digits are processed.

    print("\n--- WHILE LOOP START ---")

    print("Current integer_part:", integer_part)  # Current value: 1250500

    remainder = integer_part % 1000  # Extract last 3 digits: 500
    print("Remainder (last 3 digits):", remainder)

    integer_part = integer_part // 1000  # Remove last 3 digits: 1250
    print("Integer part after division:", integer_part)

    if integer_part > 0:  # Check if more digits remain.

        group = str(remainder).rjust(3, "0")  # Ensure 3 digits: "500"
        print("Formatted group:", group)

        final_output = "," + group + final_output  # Prepend group: ",500"
        print("Updated final_output:", final_output)

    else:  # Execute when no more digits remain.

        final_output = str(remainder) + final_output  # Add first group: "1,250,500"
        print("Updated final_output:", final_output)

    print("--- WHILE LOOP END ---")

decimal_part = decimal_part.ljust(2, "0")  # Convert "7" into "70".
print("\nFormatted decimal part:", decimal_part)

final_output += "." + decimal_part  # Combine integer and decimal parts: "1,250,500.70"
print("Final formatted number:", final_output)

print("Total Balance: $" + final_output)  # Display final currency.


# #pynative solution================================
# balance = 1250500.7

# # , adds commas, .2f adds two decimal places
# formatted_balance = f"${balance:,.2f}"

# print(f"Total Balance: {formatted_balance}")
