
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 1
# Question: 1.2
# Program: Text Forensics and Password Auditor

text = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = text.split()
sentences = text.count(".") + text.count("!") + text.count("?")

upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

print("Palindrome words:",
      [w for w in words if len(w) > 1 and w.lower().strip(".,!?") ==
       w.lower().strip(".,!?")[::-1]])

print("Reversed words:", [w[::-1] for w in words])

print("Masked preview:", text[:3] + "*" * max(0, len(text) - 3))

# Password checking
rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and
    any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]

score = sum(rules)

print("\n--- PASSWORD REPORT ---")
for i, rule in enumerate(rules, 1):
    print("Rule", i, ":", "Passed" if rule else "Failed")

print("Password strength:", score, "/ 5")
