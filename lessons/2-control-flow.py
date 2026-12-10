# IF STATEMENTS
temperature = 25

if temperature > 25:
    print("It's hot outside.")
else:
    print("The weather is nice.")

# ELIF STATEMENTS
score = 85

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")


# NESTED IF STATEMENTS
has_ticket = True
age = 15

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")


# LOOPS
for i in range(5):
    print("Hello!")

# Print numbers 0 through 4
for i in range(5):
    print(i)
# Output:
# 0
# 1
# 2
# 3
# 4

# Count from 1 to 5
for i in range(1, 6):
    print(i)
# Output: 1, 2, 3, 4, 5

# Count by 2s
for i in range(0, 10, 2):
    print(i)
# Output: 0, 2, 4, 6, 8

name = "Python"
for letter in name:
    print(letter)
# Output:
# P
# y
# t
# h
# o
# n

colors = ["red", "blue", "green"]
for color in colors:
    print(f"I like {color}")
# Output:
# I like red
# I like blue
# I like green

count = 0
while count < 5:
    print(f"Count is {count}")
    count = count + 1  # Increase count by 1
# Output:
# Count is 0
# Count is 1
# Count is 2
# Count is 3
# Count is 4
