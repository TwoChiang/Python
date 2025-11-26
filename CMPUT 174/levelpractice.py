import time

again = 'y'


while again == 'y':     
        question_number = int(input('Please enter number of the question you want to try [1/2/3/4]? '))
        print('\n')
        
        
        while again == 'y':
                
                
                #QUESTION 1
                if question_number == 1:
                        first_grade = float(input('What is the first grade? '))
                        second_grade = float(input('What is the second grade? '))
                        
                        if first_grade == second_grade:
                                print(f'{first_grade} and {second_grade} are equal.')
                        else:
                                print(f'{first_grade} and {second_grade} are NOT equal!')
                        again = input('again[y/n]? ')
                        print('\n')                        
                
                
                #QUESTION 2
                elif question_number == 2:
                        first_grade = float(input('What is the first grade? '))
                        second_grade = float(input('What is the second grade? '))
                        third_grade = float(input('What is the third grade? '))
                        
                        if first_grade > second_grade:
                                if first_grade > third_grade:
                                        print(f'The highest grade is {first_grade}')
                                else:
                                        print(f'The highest grade is {third_grade}')
                        elif second_grade > third_grade:
                                print(f'The highest grade is {second_grade}')
                        else:
                                print(f'The highest grade is {third_grade}')
                        again = input('again[y/n]? ')
                        print('\n')
                
                
                #QUESTION 3         
                elif question_number == 3:
                        first_grade = float(input('Input the grade: '))
                        
                        if first_grade >= 0 and first_grade <= 4:
                                if first_grade >= 3:
                                        print('Excellent')
                                elif first_grade >= 2.3:
                                        print('Good')
                                elif first_grade >= 1.3:
                                        print('Satisfactory')
                                elif first_grade >= 1:
                                        print('Poor')
                                else:
                                        print('Failure')
                        else:
                                print('Invalid')
                        again = input('again[y/n]? ')
                        print('\n')
                               
                                
                #QUESTION 4
                elif question_number == 4:
                        
                        # Ask for user inputs
                        first_grade = float(input('Enter marks for quiz 1 >'))
                        second_grade = float(input('Enter marks for quiz 2 >'))

                        # I put level equals to 1 here for the level to still have the value even if the if/else statement failed.
                        level = 1
                        
                        # If the marks for both quizzes are greater than or equal to 50, it will enter this if/else statement.
                        if first_grade >= 50 and second_grade >= 50:
                                level = 2
                                if first_grade >= 80 and second_grade >= 80:
                                        level = 3
                                        
                        # if the mark for the first quiz is less than 50, it will enter the if/else condition
                        elif first_grade < 50:
                                if second_grade >= 50:
                                        level = 0.1
                        
                        # If it didn't went through the condition before, it means that the first mark is greater than 50.
                        # This will check if the second mark is less than 50, and if it is, it will get 0.2 for the variable level.
                        elif second_grade < 50:
                                        level = 0.2

                        
                        # Here it will print out the corresponding equivalent of the variable level
                        if level == 0.1:
                                print('Redo quiz 1')
                        elif level == 0.2:
                                print('Redo quiz 2')
                        else:
                                print(f'Level {level}')
                                
                                
                        again = input('again[y/n]? ')
                        print('\n')                        
                                
                                
        again = input('Do you want to choose another question[y/n]? ')
        
        
        
print('Submitted by Kenji Louise Chiang')

#looked up how to use format here in https://realpython.com/python-formatted-output/
#looked up how to use and for two conditions in the if/else statements here in https://www.geeksforgeeks.org/check-multiple-conditions-in-if-statement-python/
    
