
# A simple card game implemented in pygame
# The contents of this script illustrate:
# - How to load images and draw them in pygame
# - How to handle mouse press events in pygame
# - How to create a grid of tiles/cards
# - How to implement the __eq__ or == operator for a class

import pygame
import random
random.seed(0)

# === User-defined functions === #

def main():
   # initialize all pygame modules (some need initialization)
   pygame.init()
   # create a pygame display window
   pygame.display.set_mode((1000, 520))
   # set the title of the display window
   pygame.display.set_caption('Simple Card Game')   
   # get the display surface
   w_surface = pygame.display.get_surface() 
   # create a game object
   game = Game(w_surface)
   # start the main game loop by calling the play method on the game object
   game.play() 
   # quit pygame and clean up the pygame window
   pygame.quit() 

# === User-defined classes === #

class Game:
   # An object in this class represents a complete game.

   def __init__(self, surface):
      # Initialize a Game.
      # - self: the Game to initialize
      # - surface (pygame.Surface): the display window surface object

      # === objects that are part of every game that we will discuss
      self.surface = surface
      self.bg_color = pygame.Color('black')
      
      self.FPS = 60
      self.game_Clock = pygame.time.Clock()
      self.close_clicked = False
      self.continue_game = True
      
      # === grid info
      self.num_cols = 5
      self.num_rows = 2
      self.grid = []
      self.create_grid()
      self.cards_record = []
      self.prev_card = None
   
   def create_grid(self):
      # Creates a grid of cards
      # - self: the Game object
      
      num_cards = self.num_cols * self.num_rows
      names = []
      for i in range(num_cards):
         names.append(str(i % 2)) # names are going to be "0" or "1"
      random.shuffle(names)
      
      card_width = self.surface.get_width() // self.num_cols
      card_height = self.surface.get_height() // self.num_rows
      slack = 6
      
      for i in range(self.num_cols):
         for j in range(self.num_rows):
            x = i * card_width + slack
            y = j * card_height + slack
            current_card = Card(x,y, card_width, card_height, names.pop(),
                                self.surface)
            self.grid.append(current_card)
      
         
   def play(self):
      # Play the game until the player presses the close box.
      # - self: the Game that should be continued or not.

      while not self.close_clicked:  # until player clicks close box
         # play frame
         self.handle_events()
         self.draw()            
         if self.continue_game:
            self.update()
            self.decide_continue()
         self.game_Clock.tick(self.FPS) # run at most with FPS Frames Per Second 

   def handle_events(self):
      # Handle each user event by changing the game state appropriately.
      # - self is the Game whose events will be handled

      events = pygame.event.get()
      for event in events:
         if event.type == pygame.QUIT:
            self.close_clicked = True
         if event.type == pygame.MOUSEBUTTONDOWN:
            self.handle_mouse_press()
   
   def handle_mouse_press(self):
      # Handle mouse button presses
      # - self: the Game
      
      mouse_pos = pygame.mouse.get_pos()
      
      for card in self.grid:
         
         in_card = card.inside_card(mouse_pos)
         guessed = id(card) in self.cards_record
         
         if in_card and not guessed:
            
            if self.prev_card is None:
               new_color = 3
               self.prev_card = card
            elif card == self.prev_card:
               new_color = 3
               self.prev_card = None
            else: 
               new_color = 2  # pink
               self.prev_card.set_state(new_color)
               self.prev_card = None
               
            card.set_state(new_color)    
            self.cards_record.append(id(card))
         
         if in_card:
            break

   def draw(self):
      # Draw all game objects.
      # - self is the Game to draw
      
      self.surface.fill(self.bg_color) # clear the display surface first
      
      for card in self.grid:
         card.draw()
      
      pygame.display.update() # make the updated surface appear on the display

   def update(self):
      # Update the game objects for the next frame.
      # - self is the Game to update
      
      mouse_pos = pygame.mouse.get_pos()  # returns (x,y) coordinates of mouse
      
      for card in self.grid:
         
         in_card = card.inside_card(mouse_pos)
         guessed = id(card) in self.cards_record
         
         if in_card and not guessed:
            card.set_state(1)    # card changes to blue
         elif not guessed: 
            card.set_state(0)    # card changes to yellow
         
         
         

   def decide_continue(self):
      # Check and remember if the game should continue
      # - self is the Game to check
      
      ## This is for students to implement on their own ##
      pass


class Card:
   # An object in this class represents a yellow, blue, pink, or green card
   
   def __init__(self, x_pos, y_pos, width, height, name, surface):
      # Iniatializes the card
      # - self: the Card object to initialize
      # - x_pos (float): x-coordinate of the top-left corner of the card
      # - y_pos (float): y-coordinate of the top-left corner of the card
      # - width (float): width of the card
      # - height (float): height of the card
      # - name (str): name of the card 
      # - surface (pygame.Surface): surface corresponding to the game screen
      
      self.pos = (x_pos, y_pos)
      self.dims = (width, height)
      self.name = name
      self.surface = surface
      
      # === image info
      self.colors = [
         pygame.image.load("yellow_card.png"),
         pygame.image.load("blue_card.png"),
         pygame.image.load("pink_card.png"),
         pygame.image.load("green_card.png")    
      ]
      self.current_state = 0  # current color of the card
      
   
   def draw(self):
      # draws the card onto the game screen
      # - self: the Card
      
      self.surface.blit(self.colors[self.current_state], self.pos)

   def set_state(self, new_state):
      # Sets the state of the card to a number in {0,1,2,3}
      # - self: the Card
      # - new_state (int): a number between 0 and 3
      
      self.current_state = new_state
   
   def inside_card(self, point):
      # Checks if a given point is inside of the card
      # - self: the Card
      # - point: (x,y)-coordinates of the point
      
      checks = []
      for i in range(len(point)):
         checks.append( self.pos[i] <= point[i] <= self.pos[i] + self.dims[i] )
      return all(checks)
   
   def get_name(self):
      # Returns the name of the card
      # - self: the Card
      
      return self.name
   
   def __eq__(self, other_card):
      # Check if another card has the same name
      # - self: the Card
      # - other_card (Card): another different card
      
      if not isinstance(other_card, Card):
         return False
      return self.name == other_card.get_name()


# === Call the main function === #
main()