questions = {
    "Question 1?" : "One",
    "Question 2?" : "Two",
    "Question 3?" : "Three",
    "Question 4?" : "Four",
    "Question 5?" : "Five"
}

import random 

score = 0
ask_ques = []
Qs = int(input("No of Questions Want to Answer: "))

def game():
    global score
    print("THE GAME STARTS!")
    ques = list(questions.keys())
    ask_ques = random.sample(ques, Qs)
    for items in ask_ques:
        print(items)
        ans = input()
        ans = ans.lower().strip()
        if ans == questions[items]:
            score+=1
            print("Correct Answer")
        else:
            print("Wrong Answer")
    
    print("GAME OVER!")

game()

print("YOU EARNED ", score, " points")
        




    