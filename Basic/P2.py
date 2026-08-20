# Iterate through the first 10 numbers (0–9).
# In each iteration, print the current number, the previous number, and their sum.

for i in range(10):
    if i == 0:
        print("Current Number:", i, "Previous Number: None", "Sum:", i)
    else:
        print("Current Number:", i, "Previous Number:", i - 1, "Sum:", i + (i - 1))
