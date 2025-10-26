import re

password = input("Enter password: ")
score = 0

if len(password) >= 8:
    score += 1
if re.search(r'[A-Z]', password):
    score += 1
if re.search(r'[a-z]', password):
    score += 1
if re.search(r'[0-9]', password):
    score += 1
if re.search(r'[^A-Za-z0-9]', password):
    score += 1

labels = ["Very Weak", "Weak", "Fair", "Strong", "Very Strong"]
if score >= len(labels):
    label = labels[-1]
else:
    label = labels[score]

print(f"Score: {score}/5 ({label})")
if score < 3:
    print("Tip: Use a longer password with numbers, symbols, and both uppercase and lowercase letters.")
else:
    print("Good job! Your password is fairly strong.")
