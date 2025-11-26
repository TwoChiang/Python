"""
This program will tell the user that it is thinking of a number between 1 and 10,
and then it will ask for a guess from the user,
and then print out the random generated number and the user input afterwards.
"""


# Imported the needed libraries for sleep() function and random number generator.
import time
import random


# Introductory statement of the program
print('I am thinking of a number between 1 and 10.')


# Will pause for two seconds to simulate the generating of the random number.
time.sleep(2)


# Ask for a user input
input_number = input('What is the number?')


# ramdom.randint() will generate a random number within the range given.
# str() will convert the random generated integer to a string and at the same time print it in a single line.
print('The number was ' + str(random.randint(1,10)) + '.')
time.sleep(1)


# print out the number entered by the user.
print('You guessed ' + input_number + '.')


"""
looked up on how to generate random numbers here in https://www.programiz.com/python-programming/examples/random-number
looked up on how to convert int to str here in https://careerkarma.com/blog/python-string-to-int/#:~:text=To%20convert%20a%20string%20to,as%20an%20int%20%2C%20or%20integer.

Submitted by: Kenji Louise Liu Chiang
Email: kenjilou@ualberta.ca
"""