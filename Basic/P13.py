# Iterate through a given list of numbers and print only those numbers which are divisible by 5.

numbers = [10, 20, 33, 46, 55, 60, 75, 80, 90, 100]
result = []

for i in numbers:
    if i % 5 == 0:
        result.append(i)

print("Numbers divisible by 5 are:", ", ".join(map(str, result)))
