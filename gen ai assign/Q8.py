# Leap Year Checker Program

year = int(input("Enter a year: "))

if year % 4 == 0:
    if year % 100 != 0:
        print(f"{year} is a Leap Year.")
        print("Reason: It is divisible by 4 but not divisible by 100.")
    elif year % 400 == 0:
        print(f"{year} is a Leap Year.")
        print("Reason: It is divisible by 400.")
    else:
        print(f"{year} is NOT a Leap Year.")
        print("Reason: It is divisible by 100 but not divisible by 400.")
else:
    print(f"{year} is NOT a Leap Year.")
    print("Reason: It is not divisible by 4.")