# Factorial Program

num = int(input("Enter a number: "))

if num < 0:
    print("Factorial is not defined for negative numbers.")

elif num == 0:
    print("0! = 1")

else:
    factorial = 1
    print(str(num) + "! = ", end="")

    for i in range(num, 0, -1):
        factorial = factorial * i
        print(i, end="")

        if i != 1:
            print(" × ", end="")

    print(" = " + str(factorial))