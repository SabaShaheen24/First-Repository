import numpy as np
import pandas as pd
import matplotlib as plt

# Assigning values to variables
x = 10
y = 3.5
name = "Alice"
is_student = True

print(x)           # 10
print(y)           # 3.5
print(name)        # Alice
print(is_student)  # True


greeting = "Hello"
name = "Alice"

# Concatenation
message = greeting + " " + name
print(message)  # Hello Alice

# String methods
print(name.upper())  # ALICE
print(name.lower())  # alice
print(len(name))     # 5



fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # apple

# Adding
fruits.append("orange")
print(fruits)  # ['apple', 'banana', 'cherry', 'orange']

# Removing
fruits.remove("banana")
print(fruits)  # ['apple', 'cherry', 'orange']

# Iterating
for fruit in fruits:
    print(fruit)



coordinates = (4, 5)
print(coordinates[0])  # 4
print(coordinates[1])  # 5



student = {"name": "Alice", "age": 21, "grade": "A"}

print(student["name"])  # Alice
print(student["age"])   # 21

# Adding new key
student["major"] = "Computer Science"
print(student)



numbers = {1, 2, 3, 3, 4}
print(numbers)  # {1, 2, 3, 4}

numbers.add(5)
print(numbers)  # {1, 2, 3, 4, 5}



x = 10

if x > 5:
    print("x is greater than 5")
else:
    print("x is 5 or smaller")



# For loop
for i in range(5):
    print("Number:", i)

# While loop
count = 0
while count < 3:
    print("Count:", count)
    count += 1



print(bool(0))        # False
print(bool(1))        # True
print(bool(""))       # False
print(bool("Hi"))     # True

#10. Sorting
numbers = [5, 2, 9, 1]
print(sorted(numbers))          # [1, 2, 5, 9]
print(sorted(numbers, reverse=True))  # [9, 5, 2, 1]



squares = [x**2 for x in range(6)]
print(squares)  # [0, 1, 4, 9, 16, 25]

#Chapter 3: Visualizing Data (Matplotlib)
#1. Line Chart
import matplotlib.pyplot as plt

years = [2010, 2011, 2012, 2013, 2014]
values = [5, 7, 6, 8, 7]

plt.plot(years, values)
plt.title("Line Chart Example")
plt.xlabel("Year")
plt.ylabel("Value")
plt.show()


import matplotlib.pyplot as plt

categories = ["A", "B", "C", "D"]
values = [4, 7, 3, 8]

plt.bar(categories, values)
plt.title("Bar Chart Example")
plt.show()


import matplotlib.pyplot as plt

x = [5, 7, 8, 7, 6, 9, 5, 6]
y = [99, 86, 87, 88, 100, 86, 103, 87]

plt.scatter(x, y)
plt.title("Scatter Plot Example")
plt.xlabel("X values")
plt.ylabel("Y values")
plt.show()


import matplotlib.pyplot as plt

data = [22, 87, 5, 43, 56, 73, 55, 54, 11, 20, 51, 5, 79, 31, 27]

plt.hist(data, bins=5, color="blue", edgecolor="black")
plt.title("Histogram Example")
plt.show()