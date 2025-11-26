# a simple implementation of the game of pig wiht one die
import random

# parameters for the game
num_sides = 6
player_names = ["Class", "TA"]
num_players = 2
max_points = 100

initial_prompt = "\n#----------------  Game of Pig  ----------------#\n" +\
                 "On each round, a player repeatedly rolls a die\n" +\
                 "accumulating points accordingly. If the player\nrolls " +\
                 "any number other than 1, then they add\nthe roll to " +\
                 "their current points total. If the\nplayer rolls a 1, " +\
                 "then they lose all the points\naccumulated so far.\n\n" +\
                 "After each roll, the player may choose to hold\nto " +\
                 "end their turn and score the points\naccumulated so " +\
                 "far. The first player "+\
                 "to score\n100 points wins the game!\n" +\
                 "#-----------------------------------------------#"
print(initial_prompt)

# set up statistics of the game
player = 0
scores = [0] * num_players
turn_points = [0] * num_players

# start playing
print("\n---> " + player_names[player] + ", it's your turn! <---")
while all(player_score < max_points for player_score in scores): 
    
    still_rolling = True
    num_rolls = 0
    
    # the current player starts rolling
    while still_rolling:
        
        # get an action and resolve it according to the rules
        action = input("\nChoose and action: roll, hold, or score > ")
        
        if action ==  "roll":
            dice_outcome = random.randint(1, num_sides)
            print("You rolled a " + str(dice_outcome) + "!")
            
            if dice_outcome == 1:       # lose all points and end turn
                print("You lost " + str(turn_points[player]) + " points! (⌣́_⌣̀)")
                turn_points[player] = 0
                still_rolling = False
            else:                       # accumulate points
                turn_points[player] += dice_outcome
                print("You have " + str(turn_points[player]) + " points!" )
            num_rolls += 1
        
        elif action == "hold":
            if num_rolls == 0:
                print("You must roll the die at least once!")
            else:
                print("You scored " + str(turn_points[player]) + " points! (*・◡・)")
                scores[player] += turn_points[player]
                turn_points[player] = 0
                print("Your score is " + str(scores[player]) + "!")
                still_rolling = False
        
        elif action == "score":
            for i in range(num_players):
                print(player_names[i] + " has scored " 
                      + str(scores[i]) + " points!")
            
        else:
            print(action + " is not a valid action!")
    
    if scores[player] < max_points:
        player = (player + 1) % num_players
        print("\n---> " + player_names[player] + ", it's your turn! <---")

# print scores and declare the winner of the game
print("\nThe final score is:")
for i in range(len(player_names)):
    print("\t" + player_names[i] + ":\t" + str(scores[i]))

print("\n" + player_names[player] + " wins the game! ◦°˚ヽ(*・◡・)ノ˚°◦") 