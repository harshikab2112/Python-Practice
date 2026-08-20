# Given a list of integers, find and print both the largest and the smallest numbers.
my_list = [3, 5, 1, 8, 2]

max_num = max(my_list)
min_num = min(my_list)

print("Largest number:", max_num)
print("Smallest number:", min_num)

# Second Approach

largest = my_list[0]
smallest = my_list[0]

for i in my_list:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("Largest number:", largest)
print("Smallest number:", smallest)
