# Remember Version 2
# - prompt the player to continue
# - display 4 words - one at a time

# Remember Version 1
# - display a header
# - read the instructions from a file and display the instructions

# Remember The Word Design

# clear screen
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
print('orange')
print('chair')
print('mouse')
print('sandwich')

#   - displayed one at a time
#   - some delay before each word disappears and the next one appears
#   - words are randomly chosen from a list of words
#   - words that are displayed start with different letters
# prompt player to enter a word
#   - question uses the first letter of the answer
#   - answer is chosen from the four words that are displayed
# display the feedback
# prompt player to play again