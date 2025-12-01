password = input("Enter password: ")

strength = 0

if len(password) >= 8:
    strength += 1
if any(ch.isdigit() for ch in password):
    strength += 1
if any(ch.isupper() for ch in password):
    strength += 1
if any(ch in "!@#$%^&*()" for ch in password):
    strength += 1

if strength == 4:
    print("Strong password")
elif strength == 2 or strength == 3:
    print("Moderate password")
else:
    print("Weak password")
