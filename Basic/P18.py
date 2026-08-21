# Write a program to extract each digit from an integer in the reverse order.

num = int(input("Enter an integer: "))


def reverse_digits(num):
    if num == 0:
        return 0

    sign = -1 if num < 0 else 1
    num = abs(num)

    reversed_num = str(num)[::-1]

    return sign * int(reversed_num)


print(f"The reverse of {num} is {reverse_digits(num)}")


# 2nd Approach
def reverse_digits_2(num):
    if num == 0:
        return 0

    sign = -1 if num < 0 else 1
    num = abs(num)

    reversed_num = 0

    while num > 0:
        digit = num % 10
        reversed_num = reversed_num * 10 + digit
        num //= 10

    return sign * reversed_num


print(f"The reverse of {num} is {reverse_digits_2(num)}")
