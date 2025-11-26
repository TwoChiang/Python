import random

class Card:
    def __init__(self, rank, suit):
    # Description: Initialize a card with a given suit and a rank
        self.suit = suit
        self.rank = rank
    
    def display(self):
    # Description: Display a card as a string with the name of the rank
    # and the name of the suit (e.g. 'Jack of Diamonds', 'Three of Clubs')
        card_name = {1:"Ace", 2:"Two", 3:"Three", 4:"Four", 5:"Five", 6:"Six", 7:"Seven", 8:"Eight", 9:"Nine", 10:"Ten", 11: "Jack", 12: "Queen", 13:"King"}
        self.rank = card_name[self.rank]

        print("{} of {}".format(self.rank, self.suit))

class Deck:
    def __init__(self):
    # Description: Initialize a deck by generating one of each possible card using the Card class.
    # The deck should contain one Card object for each of the 4*13=52 different cards.
        self.cards = []
        for i in ['Clubs', 'Spades', 'Hearts', 'Diamonds']:
            for j in range(1,14):
                self.cards.append(Card(j, i))
   
    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self):
    # Removes the top card drawn from the deck
        return self.cards.pop()

class Player:
    def __init__(self, name):
    # Description: Initialize a player who can keep track of the cards in their hand. Initially, the hand should be empty (no cards in it).
        self.hand = []
        self.name = name
        
    def add(self, card):
    # Adds the drawn card to the self.hand list
        self.hand.append(card.deal())
        return self

    def ace_cards(self):
    # Description: Returns the number of Ace cards in the player’s hand.
        count = 0
        for card in self.hand:
            if card.rank == 'Ace':
                count += 1
        return count

    def display(self):
    # Displays all 5 cards
        for card in self.hand:
            card.display()

def main():
    game = False

    while game == False:
    # While game has no winner, it will keep looping.
        deck = Deck()
        deck.shuffle()

        # Create both players
        player_1 = Player("player_1")
        player_2 = Player("player_2")

        # Populate the player's hands with 5 cards each
        for i in range(5):
            player_1.add(deck)
            player_2.add(deck)

        # Display the player's hands
        print('This is the hand of player 1:')
        player_1.display()
        print('\nThis is the hand of player 2:')
        player_2.display()

        # Display the number of Ace cards in each player’s hand
        print("\nNumber of ace cards in each player's hand:")
        print(f'Player 1 has {player_1.ace_cards()} aces')
        print(f'Player 2 has {player_2.ace_cards()} aces')

        print('\nResult:')
        # If the game ends in a tie, then restart the game.
        if player_1.ace_cards() == player_2.ace_cards():
            print("No winner, shuffle again")
            input('')
        # Display the winner.
        elif player_1.ace_cards() > player_2.ace_cards():
            print("Player 1 is the winner")
            game = True
        elif player_1.ace_cards() < player_2.ace_cards():
            print("Player 2 is the winner")
            game = True

main()


# Used this as my reference at https://medium.com/@anthonytapias/build-a-deck-of-cards-with-oo-python-c41913a744d3
# Looked up shuffle function here at https://docs.python.org/3.8/library/random.html#random.shuffle
# Looked up how to get card name easier at https://codereview.stackexchange.com/questions/121861/my-first-finished-python-program-a-deck-of-cards

"""
Kenji Louise Chiang
kenjilou@ualberta.ca
"""
