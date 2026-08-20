# Print the following pattern where each row contains a number repeated a specific number of times based on its value.
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

num = int(input("Enter the number of rows for the pattern: "))


def pattern(n):
    for i in range(1, n + 1):
        print((str(i) + " ") * i)


pattern(num)


# 2nd Approach
def pattern_2(n):
    for i in range(1, n + 1):
        for j in range(i):
            print(i, end=" ")
        print()


pattern_2(num)
