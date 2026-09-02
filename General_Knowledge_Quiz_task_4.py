def quiz():
    score = 0

    print("===== GENERAL KNOWLEDGE QUIZ =====")

    # Question 1
    answer = input("1. How many continents are there in the world? ")
    if answer == "7":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is 7.")

    # Question 2
    answer = input("2. Which is the largest ocean in the world? ")
    if answer.lower() == "pacific ocean":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Pacific Ocean.")

    # Question 3
    answer = input("3. Which animal is known as the King of the Jungle? ")
    if answer.lower() == "lion":
        print("Correct!")
        score += 1
    else:
        print("Wrong! The correct answer is Lion.")

    print("\nYour final score is:", score, "/ 3")


quiz()