"""

CAN I USE FORMAT IN VARIABLES?

"""

import random

def roll_die():
    generated_die = random.randint(1,6)
    return generated_die
    
def display_state(roll_die, roll_record, turn_player):
    next_player = opponent(turn_player)
    pending_pos_x = []
    pending_pos_o = []
    record_state = None

    not_in_list = 'x' not in roll_record and 'o' not in roll_record and '*' not in roll_record
    """
    This section only happens once, before rolling the first die
    """
    if not_in_list == True: # Both are at the starting position
        pending_pos_x.append(turn_player) # append x
        pending_pos_o.append(next_player) # append o
        for i in range(len(roll_record)-1): #(0, 7) cause already appended value in the first one
            pending_pos_x.append('-')
            pending_pos_o.append('-')
        record_state = ('Players begin in the starting position')
    else:
        for i in range(len(roll_record)):
            next_position = i + roll_die
            if '*' == roll_record[i]: # This means they both are at the starting position
                pending_pos_o.append(next_player)
                for j in range(next_position): # hanggat di naabot yung updated_position[next_position] magaaappend sya ng '-'
                    pending_pos_x.append('-')
                    pending_pos_o.append('-')
                pending_pos_x.append(turn_player)

                left = len(roll_record) - next_position
                for k in range(left - 1):
                    pending_pos_x.append('-')
                    pending_pos_o.append('-')
                # break
            else:
                left_track = len(roll_record) - next_position
                
                if turn_player == roll_record[i]:
                    if next_position < len(roll_record):
                        if turn_player == 'x':
                            # Section: If current player gets the same spot of the previous player
                            for j in range(len(roll_record)):
                                if roll_record[j] == 'o':
                                    last_position_o = j
                            if next_position == last_position_o:
                                for j in range(next_position): # hanggat di naabot yung updated_position[next_position] magaaappend sya ng '-'
                                    pending_pos_x.append('-')
                                pending_pos_x.append(turn_player)
                                
                                for j in range(left_track - 1):
                                    pending_pos_x.append('-')
                                
                                pending_pos_o.append('o')
                                for j in range(len(roll_record)-1):
                                    pending_pos_o.append('-')

                                record_state = (f'{turn_player} kicked the rival!')
                            # Section.

                        # if turn_player == 'x':
                            for j in range(next_position): # hanggat di naabot yung updated_position[next_position] magaaappend sya ng '-'
                                pending_pos_x.append('-')
                            pending_pos_x.append(turn_player)
                            
                            for j in range(left_track - 1):
                                pending_pos_x.append('-')
                                
                            for j in range(len(roll_record)):
                                if roll_record[j] == 'o':
                                    pending_pos_o.append('o')
                                else:
                                    pending_pos_o.append('-')    
                        else:
                            # Section: If current player gets the same spot of the previous player
                            for j in range(len(roll_record)):
                                if roll_record[j] == 'x':
                                    last_position_x = j
                            if next_position == last_position_x:
                                for j in range(next_position): # hanggat di naabot yung updated_position[next_position] magaaappend sya ng '-'
                                    pending_pos_o.append('-')
                                pending_pos_o.append(turn_player)
                                
                                for j in range(left_track - 1):
                                    pending_pos_o.append('-')
                                
                                pending_pos_x.append('x')
                                for j in range(len(roll_record)-1):
                                    pending_pos_x.append('-')

                                record_state = (f'{turn_player} kicked the rival!')
                            # Section.

                            for j in range(next_position): # hanggat di naabot yung updated_position[next_position] magaaappend sya ng '-'
                                pending_pos_o.append('-')
                            pending_pos_o.append(turn_player)

                            for j in range(left_track - 1):
                                pending_pos_o.append('-')

                            for j in range(len(roll_record)):
                                if roll_record[j] == 'x':
                                    pending_pos_x.append('x')
                                else:
                                    pending_pos_x.append('-')  
                    else:
                        for j in range(len(roll_record)):
                            if roll_record[j] == 'x':
                                pending_pos_x.append('x')
                            else:
                                pending_pos_x.append('-')

                        for j in range(len(roll_record)):
                            if roll_record[j] == 'o':
                                pending_pos_o.append('o')
                            else:
                                pending_pos_o.append('-')

                        record_state = (f'The roll was too high, player {turn_player} stays in this position')

    return pending_pos_x, pending_pos_o, record_state


"""
This section basically puts the 2 list from display_state() together
"""
def update_position(pending_pos_x, pending_pos_o, roll_record, roll_die, turn_player):
    updated_position = []
    next_player = opponent(turn_player)
    
    """
    This section is to return this value ['*','-','-','-','-','-','-','-']
    """
    if pending_pos_x[0] == 'x' and pending_pos_o[0] == 'o':
        updated_position.append('*')
        for i in range(len(roll_record)-1): #(0, 7) cause already appended value in the first one
            updated_position.append('-')
    else:
        for i in range(len(roll_record)):
            if pending_pos_x[i] == '-' and pending_pos_o[i] == '-':
                updated_position.append('-')
            else:
                if pending_pos_x[i] != '-':
                    updated_position.append('x')
                elif pending_pos_o[i] != '-':
                    updated_position.append('o')
            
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
    roll_record = update_position(pending_pos_x, pending_pos_o, roll_record, None, turn_player)

    
    while game == False:
        input(f'Player {turn_player} press enter to roll!')
        rolled_die = roll_die()
        print(f'Player {turn_player} rolled a {rolled_die}')

        pending_pos_x, pending_pos_o, record_state = display_state(rolled_die, roll_record, turn_player)

        if record_state != None:
            print(record_state)

        new_position = update_position(pending_pos_x, pending_pos_o, roll_record, rolled_die, turn_player)
        roll_record = new_position

        if roll_record[-1] != '-':
            print(f'Player {turn_player} has won!')
            break
        
        turn_player = opponent(turn_player)

main()