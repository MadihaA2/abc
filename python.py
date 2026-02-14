import random
import string

def generate_password(length=10):
    # All possible characters
    characters = string.ascii_letters + string.digits + string.punctuation
    # Randomly choose characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Example
print("Random Password:", generate_password(12))
