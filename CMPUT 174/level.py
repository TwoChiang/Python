"""
This program will tell the user which level he/she at based on the two quiz marks.
It will first ask you to enter your first and second marks,
and then the program will evaluate which level you are at or if you need to redo a quiz.
"""


# Ask for user inputs
first_grade = float(input('Enter marks for quiz 1 >'))
second_grade = float(input('Enter marks for quiz 2 >'))


# I put level equals to 1 here for the level to still have and end value even if the if/else conditions below failed.
level = 1


# If the marks for both quizzes are greater than or equal to 50, it will enter this if/else statement.
# Probably will end up either level 2 or 3.
if first_grade >= 50 and second_grade >= 50:
        level = 2
        if first_grade >= 80 and second_grade >= 80:
                level = 3
                
                
# If it didn't passed the condition mentioned above,
# That means its either the mark for the first quiz is less than 50,
# Or the mark for the second quiz is less than 50,
# Or both of the marks are less than 50.


# This if/else condition is to check if he/she needed to redo quiz 1.
elif first_grade < 50:
        if second_grade >= 50:
                level = 0.1


# If it didn't went through the condition before, it means that the first mark is greater than 50.
# This will check if the second mark is less than 50, and if it is, he/she will redo quiz 2.
elif second_grade < 50:
                level = 0.2


# Here it will print out the corresponding equivalent of the variable level
if level == 0.1:
        print('Redo quiz 1')
elif level == 0.2:
        print('Redo quiz 2')
else:
        print(f'Level {level}')
                        
  
"""
looked up how to use format here in https://realpython.com/python-formatted-output/
looked up how to use and for two conditions in the if/else statements here in https://www.geeksforgeeks.org/check-multiple-conditions-in-if-statement-python/

Submitted by: Kenji Louise Liu Chiang
Email: kenjilou@ualberta.ca
"""
    
