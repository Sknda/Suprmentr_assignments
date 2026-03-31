import hashlib
import re

# Check password strength
def is_strong_password(password):
    if len(password) < 6:
        return False
    if not re.search(r"[A-Z]", password):
        return False
    if not re.search(r"[a-z]", password):
        return False
    if not re.search(r"[0-9]", password):
        return False
    return True

# Hash password
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Registration
password = input("Create a password: ")

if not is_strong_password(password):
    print("Weak password!")
    print("Use uppercase, lowercase, digit, and min 6 characters")
else:
    hashed_password = hash_password(password)
    print("Password stored securely!")

    # Login
    login_password = input("Enter password to login: ")
    if hash_password(login_password) == hashed_password:
        print("Login successful!")
    else:
        print("Incorrect password!")