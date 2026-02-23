# Program to calculate Sum, Average, Maximum and Minimum

count = int(input("How many numbers? "))

total = 0

# Take first number separately to initialize max and min
num = int(input("Enter number 1: "))
total = total + num
maximum = num
minimum = num

# Remaining numbers
for i in range(2, count + 1):
    num = int(input("Enter number " + str(i) + ": "))
    total = total + num

    if num > maximum:
        maximum = num

    if num < minimum:
        minimum = num

average = total / count

print("\nSum:", total)
print("Average:", average)
print("Maximum:", maximum)
print("Minimum:", minimum)