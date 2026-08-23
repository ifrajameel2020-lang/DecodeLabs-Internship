import random

def password():
    letters = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"

    characters = letters + numbers
    result = ""

    length = int(input("Enter password length: "))

    if length < 4:
        print("Password length must be at least 4.")
    else:
        for i in range(length):
            result += random.choice(characters)

        print("Your password is:", result)

password()
