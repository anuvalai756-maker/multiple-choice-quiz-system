QUESTIONS = [
    
    {
        "question": "Which part of the brain is responsible for regulating balance and coordination?",
        "options": {
            "A": "Cerebellum",
            "B": "Cerebrum",
            "C": "Brainstem",
            "D": "Hypothalamus",
        },
        "answer": "A",
    },
    {
        "question": "What is the time complexity of the binary search algorithm?",
        "options": {
            "A": "O(n)",
            "B": "O(log n)",
            "C": "O(n^2)",
            "D": "O(1)",
        },
        "answer": "B",
    },
    {
        "question": "How many select lines are needed for a 32-to-1 multiplexer?",
        "options": {
            "A": "Six",
            "B": "Four",
            "C": "Five",
            "D": "Thirty-two",
        },
        "answer": "C",
    },
    {
        "question": "Which language is primarily used to style web pages?",
        "options": {
            "A": "HTML",
            "B": "Python",
            "C": "SQL",
            "D": "CSS",
        },
        "answer": "D",
    },
    {
        "question": "What is the chemical formula for water?",
        "options": {
            "A": "H2O",
            "B": "CO2",
            "C": "NaCl",
            "D": "O2",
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