
questions = (
    "What is the capital of France?",
    "What is 2 + 2?",
    "What is the largest ocean on Earth?",
    "What does ML stand for?",
    "What is training data used for?",
    "In supervised learning, what does a model learn from?",
    "What is classification?",
    "What is overfitting?",
)
options = (
    ("A) Paris", "B) London", "C) Berlin"),
    ("A) 3", "B) 4", "C) 5"),
    ("A) Atlantic Ocean", "B) Indian Ocean", "C) Pacific Ocean"),
    ("A) Machine Learning", "B) Markup Language", "C) Manual Logic"),
    ("A) Teaching a model to find patterns", "B) Turning off a model", "C) Deleting data"),
    ("A) Only random numbers", "B) Examples with known answers", "C) The computer's brand"),
    ("A) Predicting a category", "B) Sorting files by name", "C) Drawing a chart"),
    ("A) When a model memorizes training data and performs poorly on new data",
     "B) When a model learns nothing",
     "C) When a model runs out of memory"),
)
answers = ("A", "B", "C", "A", "A", "B", "A", "A")
score = 0
question_number = 0
for question in questions:
    print(question)
    question_options = options[question_number]
    choice_labels = tuple(option.split(")", 1)[0] for option in question_options)
    left_shape, right_shape = ("(", ")") if len(question_options) > 1 else ("[", "]")
    for label, option in zip(choice_labels, question_options):
        _, choice_text = option.split(") ", 1)
        print(f"{left_shape}{label}{right_shape} {choice_text}")
    accepted_choices = ", ".join(choice_labels)
    while True:
        guess = input(f"Enter {accepted_choices}, or S to skip: ").strip().upper()
        if guess in (*choice_labels, "S"):
            break
        print(f"Invalid input. Please enter {accepted_choices}, or S.")
    if guess == "S":
        print("Question skipped.")
    elif guess == answers[question_number]:
        score += 1
    question_number += 1
print(f"Your score is {score}/{len(questions)}")
print