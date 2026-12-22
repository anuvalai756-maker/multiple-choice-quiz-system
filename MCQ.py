QUESTIONS = [
    
    {
        "question": "python is a ____?",
        "options": {
            "A": "interpreted language",      
            "B": "compiled language",
            "C": "scripting language",
            "D": "functional language",
        },
        "answer": "A",
    },
    {
        "question": "Which key word is used to define a function in Python?",
        "options": {
            "A": "def",
            "B": "function",
            "C": "lambda",
            "D": "create",
        },
        "answer": "A",
    },
    {
        "question": "which of the following is used to define a block of code in pyhton Language?",
        "options": {
            "A": "indentation",
            "B": "keys",
            "C": "Functions",
            "D": "brackets",
        },
        "answer": "A",
    },
    {
        "question": "which is the correct extension for a Python file?",
        "options": {
            "A": ".txt",
            "B": ".py",
            "C": ".java",
            "D": ".exe",
        },
        "answer": "B",
    },
    {
        "question": "Which of the following character is used to give single line comments in Python?",
        "options": {
            "A": "#",
            "B": "//",
            "C": "/*",
            "D": "<!--",
        },
        "answer": "A",
    },
]

OPTION_LABELS = tuple("ABCD")


def get_answer():
    while True:
        answer = input("Your answer (A-D): ").strip().upper()
        if answer in OPTION_LABELS:
            return answer 
        else:
            print("Please enter A, B, C, or D.")


def play_quiz():
    correct_count = 0
    incorrect_count = 0
    points = 0

    print("\nWelcome to the Multiple-Choice Quiz!")
    print("There are", len(QUESTIONS), "questions. Each correct answer earns 1 point.\n")

    for number, item in enumerate(QUESTIONS, start=1):
        print("Question", number, ":", item['question'])
        for label, option in item["options"].items():
            print("  ", label, ". ", option)

        response = get_answer()
        correct_answer = item["answer"]
        print("You selected: ", response, ". ", item["options"][response])

        if response == correct_answer:
            correct_count=correct_count + 1
            points=points + 1
            print("Correct!\n")
        else:
            incorrect_count =incorrect_count + 1
            print("Incorrect. The correct answer is ",correct_answer, item['options'][correct_answer], ".\n")

    total_questions = len(QUESTIONS)
    percentage = (points / total_questions) * 100

    if percentage >= 80:
        result = "Excellent work!"
    elif percentage >= 60:
        result = "Good job!"
    elif percentage >= 40:
        result = "Keep practicing!"
    else:
        result = "Review the topics and try again!"

    print("Quiz Results")
    print("Correct responses:   ", correct_count)
    print("Incorrect responses: ", incorrect_count)
    print("Final score: ", points, "/", total_questions)
    print("Percentage: ", f"{percentage:.1f}%", )
    print(result)


def main():
    while True:
        play_quiz()
        again = input("\nWould you like to try again? (Y/N): ").strip().upper()
        while again not in ("Y", "N"):
            again = input("Please enter Y or N: ").strip().upper()
        if again == "N":
            print("Thanks for playing!")
            return

if __name__ == "__main__":
    main()
