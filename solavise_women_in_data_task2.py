score_1 = float(input("Enter score for Math: \n"))
score_2 = float(input("Enter score for Science: \n"))  
score_3 = float(input("Enter score for English: \n"))
average_score = (score_1 + score_2 + score_3) / 3
if average_score < 0 or average_score > 100:
    print("Invalid input")
elif average_score == 100:
    print("Wow! You got a Perfect Score")
elif average_score >= 90:
    print("Excellent! You got an A")
elif average_score >= 80:
    print("Very Good! You got a B")
elif average_score >= 70:
    print("Good! You got a C")
elif average_score >= 60:
    print("Needs Improvement! You got a D")
elif average_score < 60 and average_score > 0:
    print("Fail! You got an F")
else:
    print("Oh no! You failed everything")