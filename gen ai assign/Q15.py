# PRIME NUMBER PROGRAM

# -------- PART 1 --------
num = int(input("Enter a number: "))

if num < 2:
    print(num, "is NOT a prime number")

elif num == 2:
    print("2 is a PRIME number")

else:
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num, "is a PRIME number")
    else:
        print(num, "is NOT a prime number")


# -------- PART 2 --------
start = int(input("\nEnter start range: "))
end = int(input("Enter end range: "))

print("Prime numbers:", end=" ")

for number in range(start, end + 1):

    if number >= 2:
        is_prime = True

        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break

        if is_prime:
            print(number, end=" ")