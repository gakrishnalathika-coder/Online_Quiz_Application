questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web development?",
        "options": ["A. Python", "B. Java", "C. HTML", "D. C"],
        "answer": "C"
    },
    {
        "question": "What does OOP stand for?",
        "options": ["A. Object Oriented Programming",
                    "B. Open Output Program",
                    "C. Optional Object Process",
                    "D. None"],
        "answer": "A"
    }
]

score = 0

print("----- Online Quiz Application -----")

for q in questions:
    print("\n" + q["question"])
    for opt in q["options"]:
        print(opt)

    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    if user_answer == q["answer"]:
        score += 1
        print("Correct!")
    else:
        print("Wrong!")

print("\nQuiz Completed!")
print(f"Your Score: {score}/{len(questions)}")