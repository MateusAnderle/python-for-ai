# COMMENTS
"""
Block of comments can be written using triple quotes.
This is useful for writing multi-line comments or docstrings.
"""

# VARIABLES
age = 25
score = -10
first_name = "Mateus"
middle_name = "Anderle"
last_name = "da Silva"
full_name = first_name + " " + middle_name + " " + last_name
long_dash = "-" * 10
full_name_split = """
Mateus
Anderle
da
Silva
"""
is_student = True
is_teacher = False
array = ["book", "pen", "notebook"]


# IDENTATION
# Python does not use curly braces to define blocks of code. Instead, it uses indentation
# (whitespace at the beginning of a line) to define the scope of loops, functions, and classes.


# PYTHON BUILT IN FUNCTIONS
print("Hello")  # Returns the string "Hello" to the console
len(long_dash)  # Returns the length of the string

text = "Python Programming"
print(text.lower())  # "python programming"
print(text.upper())  # "PYTHON PROGRAMMING"
print(text.title())  # "Python Programming"

messy = "  hello world  "
print(messy.strip())  # "hello world" (removes whitespace)

price = "$19.99"
print(price.strip("$"))  # "19.99"

message = "I love Python programming with Python"

# Check if something exists
print("Python" in message)  # True
print(message.startswith("I"))  # True
print(message.endswith("Python"))  # True

# Find position
print(message.find("Python"))  # 7 (first occurrence)
print(message.count("Python"))  # 2 (number of times)

# Replace
new_message = message.replace("Python", "JavaScript")
print(new_message)  # "I love JavaScript programming with JavaScript"


# Booleans
can_vote = age >= 18

print(age == 25)  # True - equals
print(age != 30)  # True - not equals
print(age > 20)  # True - greater than
print(age < 30)  # True - less than
print(age >= 25)  # True - greater or equal
print(age <= 25)  # True - less or equal


# Basic math
print(10 + 3)  # 13 - Addition
print(10 - 3)  # 7  - Subtraction
print(10 * 3)  # 30 - Multiplication
print(10 / 3)  # 3.333... - Division (always gives float)

# Special operators
print(10 // 3)  # 3  - Floor division (rounds down)
print(10 % 3)  # 1  - Modulo (remainder)
print(10**3)  # 1000 - Exponent (power)


# LOGICAL OPERATORS

age = 25
has_license = True

# AND - both must be true
can_drive = age >= 16 and has_license
print(can_drive)  # True

# OR - at least one must be true
day = "Saturday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend)  # True

# NOT - reverses the value
is_adult = age >= 18
is_child = not is_adult
print(is_child)  # False

# AND: Both must be True
print(True and True)  # True
print(True and False)  # False
print(False and False)  # False

# OR: At least one must be True
print(True or False)  # True
print(False or False)  # False

# NOT: Flips the value
print(not True)  # False
print(not False)  # True

# SHORTCUTS ASSIGNMENT
# Instead of:
score = score + 10

# Write:
score += 10

# Works with all operators
x = 10
x += 5  # x is now 15
x *= 2  # x is now 30


# F STRINGS
name = "Mateus"
# Instead of:
greeting = "Hello, " + name + "!"
# Write:
greeting = f"Hello, {name}!"
