# Single question quiz
answer = input("What is the capital of France? ")
if answer == "Paris":
    print("Correct")
else:
    print("Wrong, the correct answer is Paris.")

    # Ignore Capitalisation
    answer = input("What is the capital of France? ")
if answer.lower() == "paris":
    print("Correct")
else:
    print("Wrong, the correct answer is Paris")

    # Multiple Questions

    # European capitals quiz
quiz = {
    "France": "paris",
    "Germany": "berlin",
    "Italy": "rome",
    "Spain": "madrid",
    "Portugal": "lisbon",
    "Netherlands": "amsterdam",
    "Belgium": "brussels",
    "Sweden": "stockholm",
    "Norway": "oslo",
    "Finland": "helsinki"
}

score = 0
for country, capital in quiz.items():
    answer = input(f"What is the capital of {country}? ").lower()
    if answer == capital:
        print("Correct\n")
        score += 1
    else:
        print(f"Wrong. The correct answer is {capital.title()}.\n")
print(f"Your score: {score} out of {len(quiz)}")