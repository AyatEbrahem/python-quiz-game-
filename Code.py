questions = [
    {
        "question":"What Is The Color Of The Sky ?",
        "choices": ["Read", "Blue", "Green"],
        "answer": 2
    },
    {
        "question":"What Is The Largest Animal ?",
        "choices": ["Lion", "Elephant", "Cat"],
        "answer": 2
    },
    {
        "question":"How Many Days Are In A Month ?",
        "choices": ["10", "30", "50"],
        "answer": 2
    },
    {
        "question":"What Is The Opposite Of Hot ?",
        "choices": ["Cold", "Warm", "Big"],
        "answer": 1
    },
    {
        "question":"How Many Hours Are In A Day ?",
        "choices": ["12", "24", "30"],
        "answer": 2
    },
]


def showQuestion(question):
    print(question["question"])
    for number in range(len(question["choices"])):
        print(number + 1, "-",question["choices"][number])
# showQuestion(questions[0])
# showQuestion(questions[1])
# showQuestion(questions[2])
# showQuestion(questions[3])
# showQuestion(questions[4])




def checkAnswer(question, answer):
    if answer == question["answer"]:
        print("Correct!")
        return 1
    else:
        print("Wrong!")
        return 0

score = 0
for question in questions:
    showQuestion(question)
    answer = int(input("Your Answer: "))
    score = score + checkAnswer(question, answer)
print("score:", score)
if score == 5:
    print("Excellent!")
elif score == 3:
    print("Good!")
else:
    print("Weak!")
