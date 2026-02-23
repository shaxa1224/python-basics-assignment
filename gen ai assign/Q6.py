# Grade Calculator Program
# NOTE: Enter marks between 0 and 100 only.

# Taking input
m1 = float(input("Enter marks for Subject 1: "))
m2 = float(input("Enter marks for Subject 2: "))
m3 = float(input("Enter marks for Subject 3: "))
m4 = float(input("Enter marks for Subject 4: "))
m5 = float(input("Enter marks for Subject 5: "))

# Display marks
print("\nMarks Entered:")
print("Subject 1:", m1)
print("Subject 2:", m2)
print("Subject 3:", m3)
print("Subject 4:", m4)
print("Subject 5:", m5)

# Total and percentage
total = m1 + m2 + m3 + m4 + m5
percentage = total / 5

print("\nTotal Marks (out of 500):", total)
print("Percentage:", round(percentage, 2), "%")

# Grade calculation
if percentage >= 90:
    grade = "A+ (Outstanding)"
elif percentage >= 80:
    grade = "A (Excellent)"
elif percentage >= 70:
    grade = "B (Good)"
elif percentage >= 60:
    grade = "C (Average)"
elif percentage >= 50:
    grade = "D (Pass)"
else:
    grade = "F (Fail)"

print("Grade:", grade)

# Pass/Fail condition (All subjects must be >= 40)
if m1 >= 40 and m2 >= 40 and m3 >= 40 and m4 >= 40 and m5 >= 40:
    print("Result: PASS")
else:
    print("Result: FAIL")