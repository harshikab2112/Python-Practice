# Calculate income tax for a given income based on these rules:
# First $10,000: 0% tax
# Next $10,000: 10% tax
# Remaining income: 20% tax

income = int(input("Enter your income: "))


def calculate_tax(income):
    if income <= 10000:
        return 0
    elif income <= 20000:
        payable_tax1 = (income - 10000) * 0.10
        return payable_tax1
    else:
        payable_tax1 = 10000 * 0.10
        payable_tax2 = (income - 20000) * 0.20
        return payable_tax1 + payable_tax2


print(f"The income tax for an income of ${income} is ${calculate_tax(income)}")
