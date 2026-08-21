# Create a new list from two given lists such that the new list contains odd numbers from the first list and even numbers from the second list.

list1 = [1, 2, 3, 4, 5, 6]
list2 = [7, 8, 9, 10, 11, 12]

new_list = [x for x in list1 if x % 2 != 0] + [y for y in list2 if y % 2 == 0]
print(new_list)
