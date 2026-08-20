# Write a script that takes a list containing duplicate items and returns a new list with only unique elements.
my_list = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(my_list))
print("Original list was:", my_list)
print("List with unique elements is:", unique_list)

# 2nd Approach
new_unique_list = []
for i in my_list:
    if i not in new_unique_list:
        new_unique_list.append(i)

print("Original list was:", my_list)
print("List with unique elements is:", new_unique_list)
