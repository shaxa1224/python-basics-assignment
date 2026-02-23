# Multiplication Table Program

number = int(input("Enter number: "))
end = int(input("Enter range (end): "))

print("\nMultiplication Table of", number)

for i in range(1, end + 1):
    print(number, "x", i, "=", number * i)
    
# Full Multiplication Table (1-10)

for i in range(1, 11):
    for j in range(1, 11):
        print(i * j, end="\t")
    print()