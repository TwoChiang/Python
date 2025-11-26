"""
This program is a coin toss game with recorded sessions,
It will first ask for a user input, and then generate two random inputs(tosses)
for the two computer players(Player one and Player two).

It will ask for 4 user inputs and that suffices 1 round.
After each round, a summary of score and number of series of H will be printed,
and then it will ask again at the end of every round if you want to play again.

If not, It will then print the totallity of the score.

"""

# Import needed library, specifically for generating coin toss.
import random


# This function displays the necessary intructions for this game.
def display_instructions():
    instructions_file = open('instructions.txt','r')
    instructions = instructions_file.read()
    instructions_file.close()
    print(instructions)

# This function returns a random call of coin toss(heads/tails)
def generate_call():
    coin = random.randint(1,2)
    if coin == 1:
        call = 'H'
    else:
        call = 'T'
    return call

# This function counts how many sequence of H present in the list of calls by the players.
def count_sequence(x):
    count = 0

    for i in range(4): # i is for the incrementing index variable of the list x, and range(4) is the maximum number of calls.
        if x[i] == 'H' and i != 3: # Added != 3 because as you can see the following line, I add 1, and it will go out of bounds if not added.
            if x[i] == x[i+1]: # Comparing the current value of index to the next index.
                count += 1 # Add 1 every seen sequence of H.
    return count

def main():
    again = 'y'
    total_one = 0
    total_two = 0
    total_draw = 0

    display_instructions()

    while again.lower() == 'y':
        # Needed variables
        n = 0
        points_one = 0
        points_two = 0
        sequence_one = 0
        sequence_two = 0
        calls_one = []
        calls_two = []
        
        while n != 4:
            input_call = input('Heads or Tails ? Type H or T >')

            first_call = generate_call()
            second_call = generate_call()
            print(f'Player 1 has tossed {first_call}')
            calls_one.append(first_call)
            print(f'Player 2 has tossed {second_call}')
            calls_two.append(second_call)

            # This will print which player got the same call as the user.
            if first_call == input_call:
                points_one += 1
                print('Player 1 wins')
            if second_call == input_call:
                points_two += 1
                print('Player 2 wins')
            
            # Will continue to increment to help the while loop complete 4 rounds.
            n += 1

        # Under this section displays the summary for the current round.
        print('ROUND STATS')

        if points_one > points_two:
            total_one += 1 # Save the win per round of Player one.
            print('Player 1 wins this round')
        elif points_two > points_one:
            total_two += 1 # Save the win per round of Player two.
            print('Player 2 wins this round')
        else:
            total_draw += 1 # Save the draws per round.
            print("It's a draw")

        print(f'Player 1 points tossed {calls_one}')
        print(f'Player 2 points tossed {calls_two}')
        print(f'Player 1 points {points_one}')
        print(f'Player 2 points {points_two}')

        print(f'H H found in the player 1 sequence {count_sequence(calls_one)} times')
        print(f'H H found in the player 2 sequence {count_sequence(calls_two)} times')

        # Ask the user if he/she wants to play again
        again = input('Do you want to play another round? y/n >')
    
    print('SUMMARY STATS')
    print(f'number of ties {total_draw}')
    print(f'number of player 1 wins {total_one}')
    print(f'number of player 2 wins {total_two}')

main()