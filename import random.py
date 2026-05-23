import random
import string

print(" Welcome to the Password Generator! ")

# Ask user for password length
length = int(input("Enter the desired password length: "))

# Define characters to choose from
letters = string.ascii_letters   # a-z, A-Z
digits = string.digits           # 0-9
symbols = string.punctuation     # special characters like @, #, $

# Combine all characters
all_characters = letters + digits + symbols

# Generate random password
password = "".join(random.choice(all_characters) for _ in range(length))

print("\n Your generated password is:")
print(password)
