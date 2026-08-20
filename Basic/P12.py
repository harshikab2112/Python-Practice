# Write a function to return True if the first and last number of a given list is the same.
# If the numbers are different, return False.

my_list = [1, 2, 3, 4, 5, 1, 6, 7, 8, 9, 10, 1]


def check_first_last(my_list):
    return my_list[0] == my_list[-1]


print("Original list was:", my_list)
print("Is the first and last number the same?", check_first_last(my_list))
