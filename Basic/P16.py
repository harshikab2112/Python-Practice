# Write a program to check if a given number is a palindrome (reads the same forwards and backwards).
number = int(input("Enter a number: "))
num = abs(number)


def is_palindrome(num):
    if str(num) == (str(num)[::-1]):
        return f"{num} is a palindrome."
    else:
        return f"{num} is not a palindrome."


print(is_palindrome(num))

# 2nd approach


def is_palindrome_2(num):
    if num == 0:
        return "0 is a palindrome."

    original_num = num
    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10

    if original_num == reversed_num:
        return f"{original_num} is a palindrome."
    else:
        return f"{original_num} is not a palindrome."


print(is_palindrome_2(num))
