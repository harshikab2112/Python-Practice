# Write a program that calculates the factorial of a given number (e.g., 5!) using a for loop
num = int(input("Enter a number you want to calculate factorial for: "))
factorial = 1

if num < 0:
    print("Factorial is not defined for negative numbers.")
elif num == 0:
    print(f"The factorial of {num} is: {factorial}")
else:
    for i in range(1, num + 1):
        factorial *= i
    print(f"The factorial of {num} is: {factorial}")
