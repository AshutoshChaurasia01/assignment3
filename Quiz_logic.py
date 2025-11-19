import random
import csv
import datetime
import os


def take_quiz(filename, enrollmentno):
    if not os.path.exists(filename):
        print("Quiz file not found!")
        return
    with open(filename, "r") as file_obj:
        content =file_obj.read().strip().split("\n\n")
    ques =[]
    for block in content:
        lines= block.strip().split("\n")
        if len(lines)>= 6:
            question = lines[0][3:].strip()
            options= [line for line in lines[1:5]]
            ans =lines[5].split(":")[1].strip()
            ques.append((question, options, ans))

    random.shuffle(ques)
    user_score = 0
    total = len(ques)
    print(f"\nStarting quiz: {filename.split('.')[0].upper()}")

    for i, (question, options, ans) in enumerate(ques, 1):
        print(f"Q{i}. {question}")
        for opt in options:
            print(opt)
        user_ans =input("Enter your answer (A/B/C/D): ").strip().upper()
        if user_ans == ans:
            user_score =user_score+ 1
            print("Correct!\n")
        else:
            print(f"Wrong!Correct answer: {ans}\n")

    print(f"Quiz Finished! Your Score: {user_score}/{total}")

    with open("scores.csv","a",newline='') as f:
        writer =csv.writer(f)
        if os.stat("scores.csv").st_size == 0:
            writer.writerow(["enrollmentno","category","score", "total","datetime"])
        writer.writerow([enrollmentno, filename.split('.')[0].upper(), user_score, total,
                         datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")])


def view_scores():
    if not os.path.exists("scores.csv"):
        print("No quiz records yet.")
        return

    with open("scores.csv", newline='') as f:
        reader = csv.DictReader(f)
        print("\n::SCORES::")
        for row in reader:
            print(f"{row['enrollmentno']:10} | {row['category']:8} | {row['score']}/{row['total']} | {row['datetime']}")
