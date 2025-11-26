# Remember Version 1
# - display a header
# - read the instructions from a file and display the instructions

# Remember The Word Design

# clear screen
# display header
print('-' * 80)
print('Remember the Word')
print('-' * 80)

# how a statement is evaluated?
# 1. lexical analysis - identify the token
# 2. syntax analysis - are the token put together correctly?
# 3. semantic analysis - meaning of the statement

# What is a token?
# Tokens: keywords, identifiers, literals, operators, delimiters
# keywords: import, if, else, while, for...
# identifiers: names of memory locations, functions, modules, classes...
# literals (literal tokens): 2, 3.14, 'hello', '-'
# operators: *, +, -, /, **, //, %
# delimiters: (, ), [, ], {, }

# Object - literal or identifier or Python expression
# Every object has an id, type and value
# type determines the shape and format of the object in memory
# - int (2, 8, 11)
# - float (3.14, 2.5, 0.6666667)
# - bool (True, False)
# - NoneType
# - TextIOWrapper
# - str ('Hello', "Hello", '', "")
# - function
# - modules
# - ...

# Built-in functions: print(), input(), type(), open()
# What is a function?
# Function = a reusable block of code
# A function ALWAYS returns an object. Every object has a type

# display instructions
instructions_file = open('instructions.txt', 'r')
instructions = instructions_file.read() # read() is a method
instructions_file.close()
print(instructions)

# prompt user to press Enter
# clear screen
# display header
# display words
#   - 4 words
#   - displayed one at a time
#   - some delay before each word disappears and the next one appears
#   - words are randomly chosen from a list of words
#   - words that are displayed start with different letters
# prompt player to enter a word
#   - question uses the first letter of the answer
#   - answer is chosen from the four words that are displayed
# display the feedback
# prompt player to play again