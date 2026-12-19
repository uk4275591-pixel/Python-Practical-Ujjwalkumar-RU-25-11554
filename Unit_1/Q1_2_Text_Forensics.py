# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 1 | Question: 1.2

import string

paragraph = input("Enter a paragraph: ")
password = input("Enter candidate password: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]
print("\nWord count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", sum(c.isupper() for c in paragraph))
print("Lowercase:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
print("Spaces:", paragraph.count(" "))

palindromes = [w for w in words if len(w) > 1 and w.lower().strip(string.punctuation) ==
               w.lower().strip(string.punctuation)[::-1]]
print("Palindrome words:", palindromes)
print("Reversed words:", [w[::-1] for w in words])

masked = paragraph[:2] + "*" * max(0, len(paragraph) - 4) + paragraph[-2:] if len(paragraph) > 4 else "*" * len(paragraph)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(c in string.punctuation for c in password),
    not any(c.isspace() for c in password)
]
print("Password rule results:", rules)
print("Password strength:", sum(rules), "/ 5")
