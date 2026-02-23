# Ask user for a sentence
sentence = input("Enter a sentence: ")

print("\nOriginal sentence:", sentence)
print("Total characters (with spaces):", len(sentence))
print("Total characters (without spaces):", len(sentence.replace(" ", "")))
print("Total words:", len(sentence.split()))
print("UPPERCASE:", sentence.upper())
print("lowercase:", sentence.lower())
print("Title Case:", sentence.title())

# Split the sentence into words
words = sentence.split()

#Displays first and last words of the sentence
print("First word:", words[0])
print("Last word:", words[-1])

#Reverse the sentence
reversed_sentence = ""

for char in sentence:
    reversed_sentence = char + reversed_sentence

print("Reversed sentence:", reversed_sentence)
