print("Hello , world !!")

name  = input("Enter your name!!")
print(name)


# Write a Python program to demonstrate the creation of variables and different data types.
#How to create variables in Python? 

age  = 20
pi = 6.90
name = "jayal"


print("your age is",age)
print("value of pi is",pi)
print("your name is",name)

#How to take user input using the input() function.

n = int(input("Enter a number"))
print(n)

#How to check the type of a variable dynamically using type(). 

name= "python"
print(type(name))

#Write a Python program to find greater and less than a number using 
#if_else. 

n1 = float(input("Enter a n1 number"))
n2 = float(input("Enter a n2 number"))

if n1>n2:
    print(f"{n1} is greater than{n2}")
elif n1<n2:
    print(f"{n2} is less than{n1}")
else:
     print(f"{n1} is equal than{n2}")    
     
#Write a Python program to check if a number is prime using if_else.  
 
 # Prime Number Check using if-else

# Input number from the user
num = int(input("Enter a number: "))

# Prime numbers are greater than 1
if num > 1:
    # Check for factors
    for i in range(2, num):
        if num % i == 0:
            print(f"{num} is not a prime number.")
            break
    else:
        print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
    
# Write a Python program to calculate grades based on percentage using 
#if-else ladder.

# Program to calculate grade based on percentage

# Input percentage
percentage = float(input("Enter your percentage: "))

# If-else ladder to determine grade
if percentage >= 90:
    grade = "A+"
elif percentage >= 80:
    grade = "A"
elif percentage >= 70:
    grade = "B"
elif percentage >= 60:
    grade = "C"
elif percentage >= 50:
    grade = "D"
elif percentage >= 40:
    grade = "E"
else:
    grade = "F (Fail)"

print(f"Your grade is: {grade}")

#Write a Python program to check if a person is eligible to donate blood 
#using a nested if.

# Program to check blood donation eligibility using nested if

# Input details
age = int(input("Enter your age: "))
weight = float(input("Enter your weight in kg: "))

# Check eligibility
if age >= 18:
    if weight >= 50:
        print("You are eligible to donate blood.")
    else:
        print("You are not eligible to donate blood because your weight is below 50 kg.")
else:
    print("You are not eligible to donate blood because your age is below 18.")

#Write a Python program to print each fruit in a list using a simple for 
#loop. List1 = ['apple', 'banana', 'mango']

# List of fruits
List1 = ['apple', 'banana', 'mango']

# Loop through the list and print each fruit
for fruit in List1:
    print(fruit)

#Write a Python program to find the length of each string in List1.   
# List of fruits

List1 = ['apple', 'banana', 'mango']

# Loop through the list and print each fruit with its length
for fruit in List1:
    print(f"{fruit} - Length: {len(fruit)}")
    
#Write a Python program to find a specific string in the list using a simple 
#for loop and if condition.

# List of fruits
List1 = ['apple', 'banana', 'mango']

# String to search
search_item = input("Enter the fruit to search: ")

# Flag to track if found
found = False

# Loop through the list
for fruit in List1:
    if fruit == search_item:
        print(f"{search_item} is found in the list.")
        found = True
        break

# If not found
if not found:
    print(f"{search_item} is not in the list.")

#Print this pattern using nested for loop: 
#markdown 
#Copy code 
#* 
#** 
#*** 
#**** 
#*****     
 
 # Pattern printing using nested for loop

rows = 5  # number of rows

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end="")
    print()  # move to next line after each row
    
#Write a generator function that generates the first 10 even numbers.

# Generator function for first 10 even numbers
def even_numbers():
    num = 0
    count = 0
    while count < 10:
        yield num
        num += 2
        count += 1

# Using the generator
for even in even_numbers():
    print(even)

# Write a Python program to print "Hello" using a string. 

# Store the string in a variable
message = "Hello"

# Print the string
print(message)

#Write a Python program to allocate a string to a variable and print it. 

# Allocate a string to a variable
my_string = "Python is fun!"

# Print the string
print(my_string)

#Write a Python program to print a string using triple quotes. 

# Printing a string using triple quotes
message = """This is a string
that spans multiple lines
using triple quotes in Python."""
print(message)

#Write a Python program to access the first character of a string using 
#index value.

# String variable
my_string = "Python"

# Access the first character using index 0
first_char = my_string[0]

# Print the result
print("The first character is:", first_char)

#Write a Python program to access the string from the second position 
#onwards using slicing.

# String variable
my_string = "Python"

# Slice from second position onwards (index 1 to end)
sliced_string = my_string[1:]

# Print the result
print("String from second position onwards:", sliced_string)

#Write a Python program to access a string up to the fifth character. 

# String variable
my_string = "Python Programming"

# Slice up to the fifth character (index 0 to 4)
first_five = my_string[:5]

# Print the result
print("String up to the fifth character:", first_five)

#Write a Python program to print the substring between index values 1 
#and 4.

# String variable
my_string = "Python"

# Slice from index 1 to 4 (4 is excluded)
substring = my_string[1:4]

# Print the result
print("Substring from index 1 to 4:", substring)

#Write a Python program to print a string from the last character. 

# String variable
my_string = "Python"

# Access the last character using negative index
last_char = my_string[-1]

# Print the result
print("The last character is:", last_char)

#Write a Python program to print every alternate character from the 
#string starting from index 1.

# String variable
my_string = "PythonProgramming"

# Slice starting from index 1 with step 2
alternate_chars = my_string[1::2]

# Print the result
print("Every alternate character from index 1:", alternate_chars)

#Write a Python program to skip 'banana' in a list using the continue 
#statement. List1 = ['apple', 'banana', 'mango'] 
 
# List of fruits
List1 = ['apple', 'banana', 'mango']

# Loop through the list
for fruit in List1:
    if fruit == 'banana':
        continue  # Skip banana
    print(fruit)

# Write a Python program to stop the loop once 'banana' is found using 
#the break statement.
 
 # List of fruits
List1 = ['apple', 'banana', 'mango']

# Loop through the list
for fruit in List1:
    if fruit == 'banana':
        break  # Stop loop when banana is found
    print(fruit)

#Write a Python program to demonstrate string slicing.

# String variable
my_string = "PythonProgramming"

# Different slicing examples
print("Original string:", my_string)

# Slice from index 0 to 6 (exclusive)
print("First 6 characters:", my_string[:6])

# Slice from index 7 to the end
print("From index 7 onwards:", my_string[7:])

# Slice between index 0 and 10 with step 2
print("Every second character from index 0 to 10:", my_string[0:10:2])

# Reverse the string
print("Reversed string:", my_string[::-1])

# Slice last 5 characters
print("Last 5 characters:", my_string[-5:])

#Write a Python program that manipulates and prints strings using various string methods.

# Original string
my_string = "  Python Programming is Fun!  "

print("Original string:", my_string)

# Remove leading/trailing spaces
print("Strip spaces:", my_string.strip())

# Convert to lowercase
print("Lowercase:", my_string.lower())

# Convert to uppercase
print("Uppercase:", my_string.upper())

# Title case
print("Title case:", my_string.title())

# Replace a word
print("Replace 'Fun' with 'Awesome':", my_string.replace("Fun", "Awesome"))

# Count occurrences of a letter
print("Count of 'm':", my_string.count('m'))

# Check if string starts with 'Py'
print("Starts with 'Py'?:", my_string.strip().startswith("Py"))

# Check if string ends with 'Fun!'
print("Ends with 'Fun!'?:", my_string.strip().endswith("Fun!"))

# Split into list of words
print("Split into words:", my_string.strip().split())

# Join list into string
words = ["Python", "is", "cool"]
print("Joined string:", " ".join(words))

#Write a Python program to apply the map() function to square a list of numbers.

# List of numbers
numbers = [1, 2, 3, 4, 5]

# Use map() with a lambda function to square each number
squared_numbers = list(map(lambda x: x**2, numbers))

# Print the result
print("Original list:", numbers)
print("Squared list:", squared_numbers)

#Write a Python program that uses reduce() to find the product of a list of numbers.

from functools import reduce

# List of numbers
numbers = [1, 2, 3, 4, 5]

# Use reduce to calculate the product
product = reduce(lambda x, y: x * y, numbers)

# Print the result
print("Numbers:", numbers)
print("Product:", product)

#Write a Python program that filters out even numbers using the filter() function.

# List of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Use filter() with lambda to keep only odd numbers
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))

# Print the result
print("Original numbers:", numbers)
print("Odd numbers (even numbers filtered out):", odd_numbers)


 

 