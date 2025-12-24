quiz_questions = {
    1: {
        "question": "Which continent is Nepal in?",
        "options": {
            "A": "Asia",
            "B": "Africa",
            "C": "Australia",
            "D": "Europe"
        },
        "answer": "A"
    },

    2: {
        "question": "What is the height of Mount Everest?",
        "options": {
            "A": "8848",
            "B": "8000",
            "C": "9000",
            "D": "8500"
        },
        "answer": "A"
    },

    3: {
        "question": "Which animal can truly fly?",
        "options": {
            "A": "Bat",
            "B": "Dog",
            "C": "Snake",
            "D": "Cow"
        },
        "answer": "A"
    }
}
import random

score = 0


question_keys = list(quiz_questions.keys())
random.shuffle(question_keys)

for q in question_keys:         
    print("\n", quiz_questions[q]["question"])

    for opt, val in quiz_questions[q]["options"].items():  
        print(opt, ":", val)

    user_ans = input("Choose A/B/C/D: ").upper()

    if user_ans == quiz_questions[q]["answer"]:
        print("Correct")
        score += 1
    else:
        print("Wrong")

print("\nFinal Score:", score)
