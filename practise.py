'''Functions

Write a function that accepts two numbers and returns their greatest common divisor (GCD).

Create a function that takes a string and returns the number of vowels in it.

Write a function that prints all prime numbers between two given numbers.

🔹 Classes & Objects

Define a Student class with attributes name, course, and duration. Add a method to display student details. Create 3 student objects and display their details.

Create a BankAccount class with methods deposit, withdraw, and check_balance. Implement it for at least two customers.

Implement a Rectangle class with methods to compute area and perimeter.

🔹 Inheritance & Polymorphism

Create a base class Vehicle with a method fuel_type(). Derive two classes Car and Bike that override this method with appropriate messages.

Write a program demonstrating multiple inheritance where one parent class defines eat() and another defines sleep(), and the child class uses both.

Show method overriding by creating a parent class with a sound() method and child classes Dog and Cat that implement different sounds.

🔹 Conditionals

Write a program that takes a number as input and prints whether it is positive, negative, or zero.

A company gives bonuses based on salary:

Salary < 5000 → 10% bonus

Salary 5000–10000 → 15% bonus

Salary > 10000 → 20% bonus
Write a program to calculate final salary.

Take user input for a traffic light color (red, yellow, green) and display the action to be taken.

🔹 Loops

Write a program that prints the multiplication table of a given number using a for loop.

Using a loop, count how many numbers between 1 and 100 are divisible by both 3 and 5.

Write a program to find the factorial of a number using a loop.

🔹 Input/Output & Lists

Take 5 numbers from the user, store them in a list, and print the maximum and minimum numbers.

Write a program that asks the user for their name, age, and city, and then prints them in a formatted way.

Create a program where the user enters numbers until they type "stop". Print the sum of all numbers entered.'''


'''numbers = []
print("Enter 5 numbers: ")
for i in range(5):
    num = int(input(f"Enter number {i+1}: "))
    numbers.append(num)
print("The numbers you entered are:", numbers)
print("Maximum number is:", max(numbers))
print("Minimum number is:", min(numbers))'''

name=input("Enter you name: ")
age=int(input("Enter your age: "))
city=input("Enter your city:")
print("My name is",name , "My age is",age, "I live in",city)


