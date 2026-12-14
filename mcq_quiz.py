"""Simple multiple choice question (MCQ) quiz in Python.

Run:  python mcq_quiz.py
"""

import random
from dataclasses import dataclass


@dataclass
class MCQ:
    question: str
    options: list[str]
    answer: int          # index of the correct option in `options` (0-based)
    explanation: str = ""

    def __post_init__(self):
        if not 0 <= self.answer < len(self.options):
            raise ValueError("answer must be a valid index into options")

    def ask(self, shuffle: bool = True) -> bool:
        """Show the question, read the user's choice, return True if correct."""
        order = list(range(len(self.options)))
        if shuffle:
            random.shuffle(order)

        print(f"\n{self.question}")
        for label, idx in zip("ABCD"[: len(order)] if len(order) <= 4 else
                              [chr(65 + i) for i in range(len(order))], order):
            print(f"  {label}. {self.options[idx]}")

        valid = [chr(65 + i) for i in range(len(order))]
        while True:
            choice = input("Your answer: ").strip().upper()
            if choice in valid:
                break
            print(f"Please enter one of: {', '.join(valid)}")

        chosen_idx = order[valid.index(choice)]
        correct = chosen_idx == self.answer
        if correct:
            print("✔ Correct!")
        else:
            right_label = valid[order.index(self.answer)]
            print(f"✘ Wrong. Correct answer: {right_label}. {self.options[self.answer]}")
        if self.explanation:
            print(f"  Explanation: {self.explanation}")
        return correct


def run_quiz(questions: list[MCQ]) -> None:
    random.shuffle(questions)
    score = sum(q.ask() for q in questions)
    total = len(questions)
    print(f"\nYou scored {score}/{total} ({score / total:.0%})")


if __name__ == "__main__":
    quiz = [
        MCQ(
            "Which keyword is used to define a function in Python?",
            ["func", "def", "function", "lambda"],
            answer=1,
            explanation="`def` introduces a function definition.",
        ),
        MCQ(
            "What is the output of len([1, 2, 3])?",
            ["2", "3", "4", "Error"],
            answer=1,
            explanation="The list has three elements.",
        ),
        MCQ(
            "Which data type is immutable in Python?",
            ["list", "dict", "set", "tuple"],
            answer=3,
            explanation="Tuples cannot be changed after creation.",
        ),
    ]
    run_quiz(quiz)
