# Simple Calculator Program

# Taking user input
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Performing operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
exponentiation = num1 ** num2

print("\n=== Results ===")
print(f"{num1} + {num2} = {addition}")
print(f"{num1} - {num2} = {subtraction}")
print(f"{num1} * {num2} = {multiplication}")

# Handling division and modulus carefully
if num2 != 0:
    division = num1 / num2
    modulus = num1 % num2
    print(f"{num1} / {num2} = {round(division, 2)}")
    print(f"{num1} % {num2} = {modulus}")
else:
    print("Division and Modulus not possible (division by zero).")

print(f"{num1} ^ {num2} = {exponentiation}")

