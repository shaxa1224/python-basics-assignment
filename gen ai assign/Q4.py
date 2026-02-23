# Full Combined Age Calculator

from datetime import datetime, date

# -------- Basic Version (Using Birth Year) --------
birth_year = int(input("Enter your birth year: "))
current_year = datetime.now().year

age = current_year - birth_year

print("\n=== BASIC AGE CALCULATION ===")
print("Current Age:", age, "years")
print("Age in Months:", age * 12)
print("Age in Days (approx):", age * 365)
print("Age in Hours:", age * 365 * 24)
print("Age in Minutes:", age * 365 * 24 * 60)
print("Years until 100:", 100 - age)

# -------- Bonus Version (Exact Date Calculation) --------
print("\n=== PRECISE AGE CALCULATION ===")
day = int(input("Enter birth day: "))
month = int(input("Enter birth month: "))
year = int(input("Enter birth year: "))

birth_date = date(year, month, day)
today = date.today()

days_lived = (today - birth_date).days
exact_age = days_lived // 365

print("Exact Age:", exact_age, "years")
print("Age in Months:", days_lived // 30)
print("Age in Days:", days_lived)
print("Age in Hours:", days_lived * 24)
print("Age in Minutes:", days_lived * 24 * 60)
print("Years until 100:", 100 - exact_age)