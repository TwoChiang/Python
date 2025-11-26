import random

def display_instructions():
    instructions_file = open('wp_instructions.txt','r')
    instructions = instructions_file.read()
    instructions_file.close()
    print(instructions)
def generate_word():
    word_pool = ['apple', 'banana', 'watermelon', 'kiwi', 'pineapple', 'mango']
    generated_word = random.choice(word_pool)
    return generated_word
def Enquiry(list):
    if not list:
        return 1
    else:
        return 0

def check_match(generated_word, guess_letter, progress_list):
    position_list = []
    if Enquiry(progress_list):
        for i in range(len(generated_word)):
            if guess_letter == generated_word[i]:
                position_list.append(i)
            else:
                position_list.append("")
    else:
        for i in range(len(generated_word)):
            position_list.append("")
    return position_list
        
def show_progress(generated_word, position_list):
    progress_list = []
    for i in range(len(generated_word)):
        if position_list[i] == generated_word[i]:
            position_list.append(generated_word[i])
        else:
            position_list.append('_')
    return progress_list
        
    # if not progress_list:
    #     for i in range(len(generated_word)):
    #         position_list.append('_')
    #     return position_list
    # else:
    #     for i in range(len(generated_word)):
    #         if guess_letter == generated_word[i]:
    #             position_list.append(generated_word[i])
    #         else:
    #             position_list.append('_')
    return position_list

def main():
    guesses = 4
    progress_list = []

    display_instructions()
    # generated_word = generate_word()
    generated_word = 'apple'
    position_list = check_match(generated_word, None, progress_list)
    
    while guesses != 0:
        
        print('The answer so far is ', *position_list)
        guess_letter = input(f'Guess a letter ({guesses} guesses remaining): ')
        position_list = check_match(generated_word, guess_letter, progress_list)
        if position_

        guesses -= 1
    if guesses != 0:
        print('Congrats!')
    else:
        print('You lost!')
main()

"""
looked up how to print list to string here in https://www.geeksforgeeks.org/print-lists-in-python-4-different-ways/
"""