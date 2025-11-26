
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
    pygame.display.set_mode((450, 450))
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
        self.board_size = 4
        self.grid = []
        self.create_grid()
        self.guessed = []
        self.record = []

        self.game_Clock = pygame.time.Clock()
        self.score = 0
    
    def create_grid(self):
        # Creates a grid of cards
        # - self: the Game object
        
        num_cards = self.board_size * self.board_size
        names = []
        for i in range(2): # Since 16 in total
            for j in range(1,9): # Since 8 images loaded
                names.append(j)   # 1 to 8
                # names.append(str(j))   # 1 to 8
        random.shuffle(names)
        
        width = self.surface.get_width() // self.board_size
        height = self.surface.get_height() // self.board_size

        for i in range(self.board_size):
            for j in range(self.board_size):
                x = i * width
                y = j * height
                current_card = Card(x,y, width, height, names.pop(), self.surface)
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
            if event.type == pygame.MOUSEBUTTONDOWN and self.continue_game:
                self.handle_mouse_press()
    
    def handle_mouse_press(self):
        # Handle mouse button presses
        # - self: the Game
        
        mouse_pos = pygame.mouse.get_pos()
        
        for card in self.grid:
            in_card = card.inside_card(mouse_pos)
            guessed = id(card) in self.guessed
            
            if in_card and not guessed:
                # card.set_state(3)    # make it green
                card.set_state(0)    # make it green
                self.guessed.append(id(card))
                self.record.append(card)
            
            if in_card:
                break
    
    def check_record(self):
        # Check if the cards in the record have the same name and change colors 
        # accordingly
        
        if len(self.record) == 2:
            if self.record[0] == self.record[1]:
                self.record[0].set_state(self.record[0].name)      # make it pink
                self.record[1].set_state(self.record[1].name)
                # pass
            else:
                self.record[0].set_state(self.record[0].name)      # make it pink
                self.record[1].set_state(self.record[0].name)
            self.record = []
    

    def draw(self):
        # Draw all game objects.
        # - self is the Game to draw
        
        self.surface.fill(self.bg_color) # clear the display surface first
        
        for card in self.grid:
            card.draw()
        self.draw_score()
        pygame.display.update() # make the updated surface appear on the display

    def update(self):
        # Update the game objects for the next frame.
        # - self is the Game to update
        
        mouse_pos = pygame.mouse.get_pos()
        
        for card in self.grid:
            
            in_card = card.inside_card(mouse_pos)
            guessed = id(card) in self.guessed
            
            if in_card and not guessed:
                card.set_state(0)    # make it blue
            elif not guessed:
                card.set_state(0)    # make it yellow

        self.score = pygame.time.get_ticks() // 1000
        self.check_record()

    def decide_continue(self):
        # Check and remember if the game should continue
        # - self is the Game to check
        
        ## This is for students to implement on their own ##
        pass
    
    def draw_score(self):
        # Draw the score
        string = 'Score: ' + str(self.score)
        font_size = 20
        font_name = 'Consolas'
        fg_color = pygame.Color('white')
        bg_color = None
        # Step 1: Create a font object
        # (if we want to use a default font, pass '' as font_name)
        font = pygame.font.SysFont(font_name, font_size)
        # Step 2: Render the font object
        # second arg - smooth edges, always True
        text_box = font.render(string, True, fg_color, bg_color)
        # Step 3: Determine the location of the text_box
        location = (170, 210)
        # Step 4: Blit (or pin) the text_box on the surface
        self.surface.blit(text_box, location)
        

class Card:
    # An object in this class represents a yellow, blue, pink, or green card
    
    def __init__(self, x_pos, y_pos, width, height, name, surface):
        self.pos = (x_pos, y_pos)
        self.dims = (width, height)
        self.name = name
        self.surface = surface
        self.content = ""
        
        # === cards
        self.colors = [
            pygame.image.load("image0.bmp"),
            pygame.image.load("image1.bmp"),
            pygame.image.load("image2.bmp"),
            pygame.image.load("image3.bmp"),
            pygame.image.load("image4.bmp"),
            pygame.image.load("image5.bmp"),
            pygame.image.load("image6.bmp"),
            pygame.image.load("image7.bmp"),
            pygame.image.load("image8.bmp")
            ]
        self.state = 0
    
    def draw(self):
        # draws the card onto the game screen
        # - self: the Card
        self.surface.blit(self.colors[self.state], self.pos)

    def set_state(self, new_state):
        # Sets the state of the card to a number in {0,1,2,3}
        # - self: the Card
        # - new_state (int): a number between 0 and 3
        
        self.state = new_state
    
    def inside_card(self, point): #  2 CARD TO CHECK 
        # Checks if a given point is inside of the card
        # - self: the Card
        # - point: (x,y)-coordinates of the point
        
        checks = []
        for i in range(2):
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
        
        return self.name == other_card.get_name()


    # === Call the main function === #
main()