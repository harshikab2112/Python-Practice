# Write a Python function that accepts two integer numbers.
# If the product of the two numbers is less than or equal to 1000, return their product; otherwise, return their sum.
num1 = int(input("Enter no. 1 : "))
num2 = int(input("Enter no. 2 : "))


def product_or_sum(num1, num2):
    product = num1 * num2
    if product <= 1000:
        return product
    return num1 + num2


print("Result is:", product_or_sum(num1, num2))
