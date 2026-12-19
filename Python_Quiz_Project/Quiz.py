import csv
import random

with open("questions.csv", "r") as file:
    reader = csv.DictReader(file)
    questions = list(reader)

selected_questions = random.sample(questions, 5)

score = 0

for question in selected_questions:
    print("\n" + question["question"])

    answer = input("True or False? ").strip().lower()

    if answer == question["correct_answer"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong!")

print("\nSCORE", score, "/5")