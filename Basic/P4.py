# Write a function to remove characters from a string starting from index 0 up to n and return a new string.
string = input("Enter a string: ")
n = int(input("Enter a index no. you want to remove: "))


def remove_character(string, n):
    new_string = string[n:]
    return new_string


print("Original String is:", string)
print("New String is:", remove_character(string, n))
