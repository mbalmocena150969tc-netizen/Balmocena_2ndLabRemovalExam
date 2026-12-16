# Task 2 - Strings (15 points)
#
# Create a parking ticket for a driver entering the campus. Keep the five
# input lines below. Quotation marks in examples only show spaces.
#
# Example input, one value per line
# "  jessa "       first name
# " FLORES "       last name
# " klt-4815 "     license plate
# " north lot "    parking area
# " b07 "          slot
#
# Expected output
# Driver: Jessa Flores
# Plate: KLT4815
# Location: North Lot / B07
# Ticket: JF-815
#
# 1. Remove surrounding spaces from all five entries. Use title case for
#    the names and parking area. Use uppercase for the slot.
# 2. Remove all spaces and hyphens from the plate. Convert its letters
#    to uppercase. Each plate ends in at least three digits.
# 3. Build the ticket code from the uppercase initials of the first
#    name and surname, a hyphen and the last three digits of the plate.
#    Keep leading zeros. For a compound surname use its first letter.
#
# Hints: strip(), title(), upper(), replace(), indexing and slicing.
# Use input() without prompts. Print exactly four lines.

first_name = input()
last_name = input()
plate = input()
area = input()
slot = input()

# TODO - Write your code below.

clean_first = "first_name"
clean_last = "last_name"
clean_plate = "plate"
clean_area = "area"
clean_slot = "slot"

initial = f"first_name [0]" "first_name [0]"
convert = f"initial 3" "initial [3]"

print("Driver: ")
print("Plate: ")
print("Location: ")
print("Ticket: ")