# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 1
# Question: 1.2

import re

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Word and sentence count
words = text.split()
sentences = re.split(r'[.!?]+', text)
sentences = [s for s in sentences if s.strip()]

print("\n--- TEXT REPORT ---")
print("Word Count:", len(words))
print("Sentence Count:", len(sentences))

# Character breakdown
upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindrome = [
    w for w in words
    if len(w) > 1 and
    w.isalpha() and w.lower() == w.lower()[::-1]
]
print("Palindrome Words:", palindrome)

# Reverse words
reversed_words = [w[::-1] for w in words]
print("Reversed Words:", reversed_words)

# Mask email and phone
masked = re.sub(
    r'[\w.-]+@[\w.-]+\.\w+',
    '*****@*****.com', text
)
masked = re.sub(
    r'\b\d{10}\b',
    '******' + '****',
    masked
)
print("Masked Preview:", masked)

# Password checking
score = 0

if len(password) >= 10:
    score += 1

if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1

if any(c.isdigit() for c in password):
    score += 1

if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1

if not any(c.isspace() for c in password):
    score += 1

print("\n--- PASSWORD REPORT ---")
print("Password Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")