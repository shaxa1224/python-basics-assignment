# MATHEMATICAL FUNCTIONS PROGRAM

def factorial(n):
    if n < 0:
        return "Not defined for negative numbers"
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def fibonacci(n):
    if n <= 0:
        return "Invalid input"
    if n == 1:
        return 0
    if n == 2:
        return 1
    a = 0
    b = 1
    for i in range(3, n + 1):
        c = a + b
        a = b
        b = c
    return b

def sum_of_digits(n):
    total = 0
    for digit in str(abs(n)):
        total += int(digit)
    return total

def reverse_number(n):
    reversed_num = 0
    while n > 0:
        digit = n % 10
        reversed_num = reversed_num * 10 + digit
        n = n // 10
    return reversed_num

def is_armstrong(n):
    power = len(str(n))
    total = 0
    for digit in str(n):
        total += int(digit) ** power
    return total == n

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // gcd(a, b)

def is_perfect_number(n):
    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i
    return total == n

def math_menu():
    while True:
        print("\n=== MATH MENU ===")
        print("1. Factorial")
        print("2. Prime Check")
        print("3. Fibonacci (nth)")
        print("4. Sum of Digits")
        print("5. Reverse Number")
        print("6. Armstrong Check")
        print("7. GCD")
        print("8. LCM")
        print("9. Perfect Number Check")
        print("10. Exit")

        choice = int(input("Enter choice: "))

        if choice == 10:
            print("Exiting...")
            break

        elif choice == 1:
            n = int(input("Enter number: "))
            print("Factorial:", factorial(n))

        elif choice == 2:
            n = int(input("Enter number: "))
            print("Prime:", is_prime(n))

        elif choice == 3:
            n = int(input("Enter position: "))
            print("Fibonacci number:", fibonacci(n))

        elif choice == 4:
            n = int(input("Enter number: "))
            print("Sum of digits:", sum_of_digits(n))

        elif choice == 5:
            n = int(input("Enter number: "))
            print("Reversed number:", reverse_number(n))

        elif choice == 6:
            n = int(input("Enter number: "))
            print("Armstrong:", is_armstrong(n))

        elif choice == 7:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("GCD:", gcd(a, b))

        elif choice == 8:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("LCM:", lcm(a, b))

        elif choice == 9:
            n = int(input("Enter number: "))
            print("Perfect Number:", is_perfect_number(n))

        else:
            print("Invalid choice")

# Run menu
math_menu()