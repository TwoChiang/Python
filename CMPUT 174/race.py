"""
A simple 2 player racing game. Each player rolls a 6-sided die
and moves forward in a lane based on the value of the die.
In order to win the game, a player must move their game piece
exactly onto the last position

"""
import random

def roll_die():
    generated_die = random.randint(1,6)
    return generated_die
    
def display_state(roll_die, roll_record, turn_player):
    next_player = opponent(turn_player)
    pending_pos_x = ['-','-','-','-','-','-','-','-']
    pending_pos_o = ['-','-','-','-','-','-','-','-']
    record_state = None

    not_in_list = turn_player not in roll_record and next_player not in roll_record and '*' not in roll_record
    if not_in_list == True:
    # This only happen once, and it happens in the beginning
        pending_pos_x[0] = turn_player
        pending_pos_o[0] = next_player
        record_state = ('Players begin in the starting position')
    else:
        for j in range(len(roll_record)):
        # To find the last position of both players.
            if roll_record[j] == 'x':
                last_position_x = j
            elif roll_record[j] == 'o':
                last_position_o = j

        for i in range(len(roll_record)):
            next_position = i + roll_die
            if '*' == roll_record[i]:
            # This means they both are at the starting position
                pending_pos_o[i] = next_player
                pending_pos_x[next_position] = turn_player
            else:
                if turn_player == roll_record[i]: # Need this to increment the i in the next_position
                    if next_position < len(roll_record):
                        if turn_player == 'x':
                            if next_position == last_position_o:
                            # If current player gets the same spot of the previous player
                                pending_pos_x[next_position] = turn_player                
                                pending_pos_o[0] = next_player
                                record_state = (f'{turn_player} kicked the rival!')
                            else:
                                pending_pos_x[next_position] = turn_player
                                pending_pos_o[last_position_o] = next_player    
                        else:
                        # If turn_player is 'o'
                            if next_position == last_position_x:
                                pending_pos_o[next_position] = turn_player
                                pending_pos_x[0] = next_player
                                record_state = (f'{turn_player} kicked the rival!')
                            else:
                                pending_pos_o[next_position] = turn_player
                                pending_pos_x[last_position_x] = next_player
                    else: 
                    # The last position of turn_player added with the rolled die is more than 8 or the race track
                        pending_pos_x[last_position_x] = 'x'
                        pending_pos_o[last_position_o] = 'o'
                        record_state = (f'The roll was too high, player {turn_player} stays in this position')

    return pending_pos_x, pending_pos_o, record_state

def update_position(pending_pos_x, pending_pos_o, roll_record):
    # This function basically puts that two list from display_state() together
    updated_position = ['-','-','-','-','-','-','-','-']
    
    if pending_pos_x[0] == 'x' and pending_pos_o[0] == 'o':
    # Happens when both players are at the beginning
        updated_position[0] = '*'
    else:
        for i in range(len(roll_record)):
            if pending_pos_x[i] == '-' and pending_pos_o[i] == '-':
                updated_position[i] = '-'
            else:
            # This means that in index i of both pending_list, there is one of them that has a player value
                if pending_pos_x[i] != '-':
                    updated_position[i] = 'x'
                elif pending_pos_o[i] != '-':
                    updated_position[i] = 'o'
            
    print('*' * 36)
    print('update:', *updated_position)
    print('*' * 36)
    return updated_position

def check_game_over(roll_record, player):
    if roll_record[-1] == player:
        return True
    else:
        return False
def opponent(player):
    if player == 'x':
        return 'o'
    else:
        return 'x'

def main():
    game = False
    roll_record = ['-','-','-','-','-','-','-','-']
    turn_player = 'x'
    pending_pos_x, pending_pos_o, record_state = display_state(None, roll_record, turn_player)
    print(record_state)
    roll_record = update_position(pending_pos_x, pending_pos_o, roll_record)

    while game == False:
        input(f'Player {turn_player} press enter to roll!')
        rolled_die = roll_die()
        print(f'Player {turn_player} rolled a {rolled_die}')

        pending_pos_x, pending_pos_o, record_state = display_state(rolled_die, roll_record, turn_player)
        if record_state != None:
            print(record_state)

        new_position = update_position(pending_pos_x, pending_pos_o, roll_record)
        roll_record = new_position

        if roll_record[-1] != '-':
            print(f'Player {turn_player} has won!')
            break
        turn_player = opponent(turn_player)
main()

"""
Submitted by: Kenji Louise Chiang
Email address: kenjilou@ualberta.ca

"""