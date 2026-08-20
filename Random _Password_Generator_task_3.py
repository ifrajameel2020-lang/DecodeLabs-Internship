import random

def password():
    letters = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"

    characters = letters + numbers
    result = ""

    length = int(input("Enter password length: "))

    for i in range(length):
        result += random.choice(characters)

    print("Your password is:", result)

password()