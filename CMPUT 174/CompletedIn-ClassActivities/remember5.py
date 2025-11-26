# Remember Version 5
# - SW Quality 1
#    * identify "near" duplicate adjacent line groups
#    * replace the line group with an iterative statement (for / while)

# Remember Version 4
# - clear the terminal window

# Remember Version 3
# - prompt a player to answer a question
# - give conditional feedback

# Remember Version 2
# - prompt the player to continue
# - display 4 words - one at a time

# Remember Version 1
# - display a header
# - read the instructions from a file and display the instructions

# Remember The Word Design

import time
import os

if os.name == 'posix':
    clear_command = 'clear'
else:
    clear_command = 'cls'
# clear screen
os.system(clear_command)

# display header
print('-' * 80)
print('Remember the Word')
print('-' * 80)

# display instructions
instructions_file = open('instructions.txt', 'r')
instructions = instructions_file.read() # read() is a method
instructions_file.close()
print(instructions)

# prompt user to press Enter
input('Press Enter key to display the words')

# clear screen
# display header
# display words
#   - 4 words
all_words = ['orange', 'chair', 'mouse', 'sandwich']

os.system(clear_command)

for word in all_words:
    # display header
    print('-' * 80)
    print('Remember the Word')
    print('-' * 80)
    print(word)
    time.sleep(1)
    os.system(clear_command)


#   - displayed one at a time
#   - some delay before each word disappears and the next one appears
#   - words are randomly chosen from a list of words
#   - words that are displayed start with different letters

os.system(clear_command)
# display header
print('-' * 80)
print('Remember the Word')
print('-' * 80)

# prompt player to enter a word
guess = input('What word starts with the letter c? ')
# display feedback
if guess == 'chair':
    print('Congratulations, you are correct!')
else:
    print('Sorry, you entered ' + guess)
print('The answer was chair.')


#   - question uses the first letter of the answer
#   - answer is chosen from the four words that are displayed
# display the feedback
# prompt player to play again