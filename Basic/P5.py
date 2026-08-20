# Write a program to swap the values of two variables, a and b, without using a third temporary variable.
num1 = int(input("Enter no. 1 : "))
num2 = int(input("Enter no. 2 : "))
print("Before swapping: num1 =", num1, "num2 =", num2)
num1, num2 = num2, num1
print("After swapping: num1 =", num1, "num2 =", num2)
