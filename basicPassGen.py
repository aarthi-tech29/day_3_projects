import random
import string

# Function to generate password
def generate_password(length=8, use_numbers=True, use_symbols=True):
    # Character sets
    lowercase_chars = string.ascii_lowercase
    uppercase_chars = string.ascii_uppercase
    numbers = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?/"

    # Start with letters
    all_chars = lowercase_chars + uppercase_chars

    # Add numbers if selected
    if use_numbers:
        all_chars += numbers
    
    # Add symbols if selected
    if use_symbols:
        all_chars += symbols

    # Ensure valid input
    if length < 4:
        return "Password length should be at least 4 characters."
    
    # Generate password using random.choice()
    password = "".join(random.choice(all_chars) for _ in range(length))
    
    return password

print("Generated Password:", generate_password(9, use_numbers=True, use_symbols=True))
