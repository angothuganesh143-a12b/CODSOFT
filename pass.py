import random
import string

# Step 1: Get password length from user
length = int(input("Enter the length of the password: "))

# Step 2: Define characters to use
characters = string.ascii_letters + string.digits + string.punctuation

# Step 3: Generate password
password = ""
for i in range(length):
    password += random.choice(characters)

# Step 4: Display password
print("Generated Password:", password)
