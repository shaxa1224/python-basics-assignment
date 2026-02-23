# Palindrome Checker

text = input("Enter word/number: ")

original = text
lower_text = text.lower()

# Reverse manually using loop
reversed_text = ""

for ch in lower_text:
    reversed_text = ch + reversed_text

print("\nOriginal:", original)
print("Reversed:", reversed_text)

if lower_text == reversed_text:
    print("Result: PALINDROME")
else:
    print("Result: NOT A PALINDROME")