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
def check_match(generated_word, guess_letter):
    position_list = []
    for i in range(len(generated_word)):
        if guess_letter == generated_word[i]:
            position_list.append(i)
        else:
            position_list.append(None)
    return position_list
def show_progress(generated_word, position_list):
    progress_list = []
    for i in range(len(generated_word)):
        if i == position_list[i]:
            progress_list.append(generated_word[i])
        else:
            progress_list.append('_')
    return progress_list
def credit_progress(generated_word, position_list, new_position_list):
    for i in range(len(generated_word)):
        if position_list[i] != None:
            new_position_list[i] = position_list[i]
    return new_position_list
def check_win(generated_word, progress_list):
    not_in_list = '_' not in progress_list
    return not_in_list
def check_letter(generated_word, position_list):
    checker = False
    for i in range(len(generated_word)):
        if position_list[i] == None:
            checker = True
        else:
            checker = False
            break
    return checker
def check_repitition(guess_letter, all_guesses):
    for i in range(len(all_guesses)):
        if guess_letter == all_guesses[i]:
            return True
    return False

def main():
    guesses = 4
    new_position_list = []
    all_guesses = []
    display_instructions()
    generated_word = generate_word()
    position_list = check_match(generated_word, None)
    new_position_list = check_match(generated_word, None)
    progress_list = show_progress(position_list, generated_word)
    print('The answer so far is ', *progress_list)

    while guesses != 0:
        guess_letter = input(f'Guess a letter ({guesses} guesses remaining): ')
        
        position_list = check_match(generated_word, guess_letter)
        if check_letter(generated_word,position_list) == True:
            guesses -= 1
        elif check_repitition(guess_letter, all_guesses) == True:
            guesses -= 1
        all_guesses.append(guess_letter)
        
        new_position_list = credit_progress(generated_word, position_list, new_position_list)
        progress_list = show_progress(generated_word, new_position_list)
        print('The answer so far is ', *progress_list)

        if check_win(generated_word, progress_list) == True:
            print(f'Good Job! You found the word {generated_word}!')
            input('Press enter to end the game. ')
            break
    if check_win(generated_word, progress_list) == False:
        print(f'Not quite, the correct word was {generated_word}. Better luck next time')
        input('Press enter to end the game. ') 

main()

"""
looked up how to print list to string here in https://www.geeksforgeeks.org/print-lists-in-python-4-different-ways/
looked up how to check if an element is not in the list here in https://www.kite.com/python/answers/how-to-check-if-an-element-is-not-in-a-list-in-python
"""