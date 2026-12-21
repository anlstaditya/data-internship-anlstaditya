"""
Day 2: Python Fundamentals (10 Programs Matching Report)
Author: Aditya Pandurang Shejole
"""

# 1. Calculator
x = float(input("1. Calculator - Enter first number: "))
op = input("Enter operator (+, -, *, /): ").strip()
y = float(input("Enter second number: "))
if op == "+":
    print(f"Result: {x + y}")
elif op == "-":
    print(f"Result: {x - y}")
elif op == "*":
    print(f"Result: {x * y}")
elif op == "/":
    print(f"Result: {x / y}" if y != 0 else "Error: Cannot divide by zero.")
else:
    print("Error: Invalid operator.")

# 2. Even or Odd
num = int(input("\n2. Even/Odd - Enter an integer: "))
print(f"{num} is even." if num % 2 == 0 else f"{num} is odd.")

# 3. Positive or Negative
val = float(input("\n3. Positive/Negative - Enter a number: "))
if val > 0:
    print("Positive number")
elif val < 0:
    print("Negative number")
else:
    print("Zero")

# 4. Largest of Three Numbers
a = float(input("\n4. Largest of Three - Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c
print(f"Largest number: {largest}")

# 5. Student Grade Calculator
marks = float(input("\n5. Grade Calculator - Enter marks (0 to 100): "))
if marks < 0 or marks > 100:
    print("Invalid marks. Enter a value between 0 and 100.")
elif marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
elif marks >= 40:
    print("Grade: E")
else:
    print("Grade: F")

# 6. Multiplication Table
table_num = int(input("\n6. Multiplication Table - Enter a number: "))
for i in range(1, 11):
    print(f"{table_num} x {i} = {table_num * i}")

# 7. Factorial
fact_num = int(input("\n7. Factorial - Enter a non-negative integer: "))
if fact_num < 0:
    print("Factorial is not defined for negative integers.")
else:
    fact = 1
    for i in range(1, fact_num + 1):
        fact *= i
    print(f"Factorial of {fact_num} is {fact}")

# 8. Fibonacci Series
terms = int(input("\n8. Fibonacci - Enter number of terms: "))
if terms <= 0:
    print("Enter a positive number of terms.")
else:
    first, second = 0, 1
    series = []
    for _ in range(terms):
        series.append(str(first))
        first, second = second, first + second
    print(" ".join(series))

# 9. Count Vowels
text_vowels = input("\n9. Count Vowels - Enter a string: ")
vowels = sum(1 for ch in text_vowels.lower() if ch in "aeiou")
print(f"Number of vowels: {vowels}")

# 10. Reverse a String
text_rev = input("\n10. Reverse String - Enter a string: ")
print(f"Reversed string: {text_rev[::-1]}")
