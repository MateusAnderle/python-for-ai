# PYTHON BUILT-IN FUNCTIONS

print("Hello, World!")  # Output: Hello, World!
len([1, 2, 3])  # Output: 3
max([1, 2, 3])  # Output: 3
min([1, 2, 3])  # Output: 1
sum([1, 2, 3])  # Output: 6

# USER-DEFINED FUNCTIONS
# Always define functions before calling them


def function_name():
    return "Hello, World!"


def function_name_without_return():
    print("Hello, World without return!")


def empty_function():
    pass  # Placeholder for future code


empty_function()
function_name()
function_name_without_return()


def check_weather():
    temperature = 25
    if temperature > 30:
        print("It's hot!")
    else:
        print("Nice weather!")


check_weather()


##################################################################


# GLOBAL VARIABLES AND MODIFYING THEM INSIDE FUNCTIONS
counter = 0  # Global variable


def increment():
    global counter  # Declare we want to modify the global variable
    counter += 1


increment()
increment()
print(counter)  # 2


##################################################################

# PARAMETERS AND ARGUMENTS


def introduce(name, age):
    print(f"My name is {name}")
    print(f"I am {age} years old")


# Call with values
introduce("Alice", 25)
introduce("Bob", 30)


# Default parameters
def greet(name, greeting="Hello"):
    print(f"{greeting}, {name}!")


# Use default
greet("Alice")  # Hello, Alice!

# Override default
greet("Bob", "Hi")  # Hi, Bob!
greet("Charlie", "Hey")  # Hey, Charlie!


# Keyword arguments allow you to specify which parameter you are passing a value to, regardless of the order.
def create_profile(name, age, city):
    print(f"{name}, {age}, from {city}")


# Positional arguments (order matters)
create_profile("Alice", 25, "NYC")

# Keyword arguments (order doesn't matter)
create_profile(city="NYC", age=25, name="Alice")
create_profile(name="Bob", city="LA", age=30)


# RETURNING VALUES FROM FUNCTIONS


def double(number):
    return number * 2


# Store in variable
result = double(5)

# Use in expressions
total = double(5) + double(3)  # 10 + 6 = 16

# Pass to other functions
print(double(10))  # 20

# Use in conditions
if double(7) > 10:
    print("Big number!")


#### RETURNING MULTIPLE VALUES


def get_min_max(numbers):
    return min(numbers), max(numbers)


# Get both values
minimum, maximum = get_min_max([5, 2, 8, 1, 9])
print(f"Min: {minimum}, Max: {maximum}")  # Min: 1, Max: 9

# Or as a tuple
result = get_min_max([5, 2, 8, 1, 9])
print(result)  # (1, 9)
