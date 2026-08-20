# Write a program to count the total number of vowels (a, e, i, o, u) present in a given sentence.

sentence = input("Enter a sentence:")

vowels = "aeiouAEIOU"
count = 0

for char in sentence:
    if char in vowels:
        count += 1

print("Total number of vowels:", count)
