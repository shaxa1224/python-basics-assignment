# Family Movie Ticket Pricing System

# Input day of week (name)
day = input("Enter day of week: ").lower()

# Number of family members
members = int(input("Enter number of family members: "))

total_base_price = 0

for i in range(1, members + 1):
    age = int(input(f"Enter age of person {i}: "))

    # Age-based pricing
    if age < 3:
        price = 0
        print("Person", i, ": Free")
    elif age <= 12:
        price = 150
        print("Person", i, ": Child - ₹150")
    elif age <= 59:
        price = 300
        print("Person", i, ": Adult - ₹300")
    else:
        price = 200
        print("Person", i, ": Senior - ₹200")

    total_base_price += price

# Day-based discount
if day in ["friday", "saturday", "sunday"]:
    discount = 0.20 * total_base_price
else:
    discount = 0

final_amount = total_base_price - discount

# Display bill
print("\n=== FAMILY TICKET BILL ===")
print("Total Base Price: ₹", total_base_price)
print("Discount: ₹", round(discount, 2))
print("Final Amount: ₹", round(final_amount, 2))