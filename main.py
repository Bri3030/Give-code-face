#Grade Checker












#This part of the progranm first allows the user to input the grades of their different courses ad then the program tells the user their grade and also whether they have passed or failed the course. 

course1_score=float(input('Enter your score for this first course: ' ))
if course1_score>=80:
    print('You got an A in this course! ')
elif course1_score>=70:
    print('You got a B in this course!')
elif course1_score>=60:
    print('You got a C in this course!')
elif course1_score>=50:
    print('You got a D in this course!')
else:
    print('You did not pass this course.')  
course2_score=float(input('Enter your score for this second course: ' ))
if course2_score>=80:
    print('You got an A in this course! ')
elif course2_score>=70:
    print('You got a B in this course!')
elif course2_score>=60:
    print('You got a C in this course!')
elif course2_score>=50:
    print('You got a D in this course!')
else:
    print('You did not pass this course.')  
course3_score=float(input('Enter your score for this third course: ' ))
if course3_score>=80:
    print('You got an A in this course! ')
elif course3_score>=70:
    print('You got a B in this course!')
elif course3_score>=60:
    print('You got a C in this course!')
elif course3_score>=50:
    print('You got a D in this course!')
else:
    print('You did not pass this course.')
#This part of the code provides the average score for the courses and it doe sthat by additon them and diving by three and it also tells the user whether they have passed or failed based on theor average.

Average_score=(course1_score+course2_score+course3_score)/3
if Average_score>=50:
    print('You passed the semester with an average score of: ', Average_score)
else: 
    print('You did not pass the semester with an average score of: ', Average_score)    
