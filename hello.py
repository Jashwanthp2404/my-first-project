import time

def welcome():
    print("\n" + "=" * 45)
    print("       WELCOME TO QUIZ MASTER")
    print("=" * 45)
    name = input("\nEnter your name: ")
    print(f"\nHello {name}! Let's test your knowledge!")
    time.sleep(1)
    return name


def play_quiz(name):

    questions = [
        {
            "question": "Which language is used for AI development?",
            "options": ["A. HTML", "B. Python", "C. CSS", "D. SQL"],
            "answer": "B"
        },
        {
            "question": "Which is the brain of a computer?",
            "options": ["A. RAM", "B. Monitor", "C. CPU", "D. Keyboard"],
            "answer": "C"
        },
        {
            "question": "What does HTML stand for?",
            "options": [
                "A. Hyper Text Markup Language",
                "B. High Tech Modern Language",
                "C. Hyper Transfer Machine Language",
                "D. Home Tool Markup Language"
            ],
            "answer": "A"
        },
        {
            "question": "Which company developed Python?",
            "options": [
                "A. Microsoft",
                "B. Google",
                "C. Python Software Foundation",
                "D. Apple"
            ],
            "answer": "C"
        },
        {
            "question": "Which data structure follows FIFO?",
            "options": [
                "A. Stack",
                "B. Queue",
                "C. Tree",
                "D. Graph"
            ],
            "answer": "B"
        }
    ]

    score = 0

    for i, q in enumerate(questions, 1):

        print("\n" + "-" * 45)
        print(f"QUESTION {i}/{len(questions)}")
        print(q["question"])

        for option in q["options"]:
            print(option)

        while True:
            answer = input("\nYour answer (A/B/C/D): ").upper()

            if answer in ["A", "B", "C", "D"]:
                break

            print("Invalid choice! Please enter A, B, C or D.")

        if answer == q["answer"]:
            print("Correct answer! 🎉")
            score += 1
        else:
            print(f"Wrong answer! Correct answer: {q['answer']}")

        time.sleep(1)

    print("\n" + "=" * 45)
    print("             QUIZ RESULTS")
    print("=" * 45)

    print(f"Player: {name}")
    print(f"Your score: {score}/{len(questions)}")

    percentage = (score / len(questions)) * 100

    print(f"Percentage: {percentage:.1f}%")

    if percentage == 100:
        print("Excellent! You're a genius!")
    elif percentage >= 60:
        print("Great job! Keep learning!")
    else:
        print("Keep practising! You can improve!")

    print("=" * 45)


def main():

    name = welcome()

    while True:

        play_quiz(name)

        again = input("\nWould you like to play again? (yes/no): ")

        if again.lower() != "yes":
            print(f"\nThank you for playing, {name}!")
            print("See you next time!")
            break


main()
