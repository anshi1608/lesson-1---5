print ("welcome to the game")
score = 0

Q1 = input("what is the largest continent? A - Europe, B - Asia, C - North America")

if Q1 == "B":
    print ("correct answer")
    score = score + 10 
    print ("the score is", score)
else:
    print ("the answer is incorrect")

Q2 = input ("How many months in a year? A - 13, B - 11, C - 12 ")

if Q2 == "C":
    print ("the answer is correct")
    score = score + 10
    print ("your score is", score)
else: 
    print ("answer is incorrect")
    

