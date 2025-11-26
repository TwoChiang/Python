# Poke The Dots v3a
# When the game starts, dots can collide - solve that!
# Advanced collision detection

import pygame
import random
import math

# User-defined functions

def main():
    # initialize all pygame modules (some need initialization)
    pygame.init()
    # create a pygame display window
    pygame.display.set_mode((500, 400))
    # set the title of the display window
    pygame.display.set_caption('== Poke The Dots ==')   
    # get the display surface
    w_surface = pygame.display.get_surface() 
    # create a game object
    game = Game(w_surface)
    # start the main game loop by calling the play method on the game object
    game.play() 
    # quit pygame and clean up the pygame window
    pygame.quit() 


# User-defined classes

class Game:
    # An object in this class represents a complete game.

    def __init__(self, surface):
        # Initialize a Game.
        # - self is the Game to initialize
        # - surface is the display window surface object

        # === objects that are part of every game that we will discuss
        self.surface = surface
        self.bg_color = pygame.Color('black')

        self.FPS = 60
        self.game_Clock = pygame.time.Clock()
        self.close_clicked = False
        self.continue_game = True
        
        self.create_dots()
        # === game specific objects
        # a number of seconds since the game started
        self.score = 0
        #self.max_frames = 150
        #self.frame_counter = 0

    def create_dots(self):
        # create and randomize the dots (TWO) at the start of the game such that
        # the dots are not touching each other at the start of the game
        # - self is the Game
        self.small_dot = Dot('red', 30, [50, 50], [1, 2], self.surface)
        self.big_dot = Dot('blue', 40, [200, 100], [2, 1], self.surface)
        # Randomize the dots
        self.small_dot.randomize()
        self.big_dot.randomize()
        # Make sure that the dots do not collide
        while self.small_dot.collide(self.big_dot, 10):
            self.small_dot.randomize()
            self.big_dot.randomize()

    def play(self):
        # Play the game until the player presses the close box.
        # - self is the Game that should be continued or not.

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
            elif event.type == pygame.MOUSEBUTTONUP and self.continue_game:
                self.handle_mouse_up()

    def handle_mouse_up(self):
        self.small_dot.randomize()
        self.big_dot.randomize()

    def draw(self):
        # Draw all game objects.
        # - self is the Game to draw

        self.surface.fill(self.bg_color) # clear the display surface first
        self.small_dot.draw()
        self.big_dot.draw()
        if self.continue_game == False:
            self.draw_game_over()
        self.draw_score()
        pygame.display.update() # make the updated surface appear on the display

    def update(self):
        # Update the game objects for the next frame.
        # - self is the Game to update

        self.small_dot.move()
        self.big_dot.move()
        self.score = pygame.time.get_ticks() // 1000

    def decide_continue(self):
        # Check and remember if the game should continue
        # - self is the Game to check
        if self.big_dot.collide(self.small_dot):
            self.continue_game = False
            
    def draw_score(self):
        # Draw the score
        string = 'Score: ' + str(self.score)
        font_size = 70
        font_name = 'Times New Roman'
        fg_color = pygame.Color('white')
        bg_color = None
        # Step 1: Create a font object
        # (if we want to use a default font, pass '' as font_name)
        font = pygame.font.SysFont(font_name, font_size)
        # Step 2: Render the font object
        # second arg - smooth edges, always True
        text_box = font.render(string, True, fg_color, bg_color)
        # Step 3: Determine the location of the text_box
        location = (0, 0)
        # Step 4: Blit (or pin) the text_box on the surface
        self.surface.blit(text_box, location)
        
    def draw_game_over(self):
        string = 'Game over'
        font_size = 100
        font_name = 'Times New Roman'
        fg_color = pygame.Color('red')
        bg_color = None
        # Step 1: Create a font object
        # (if we want to use a default font, pass '' as font_name)
        font = pygame.font.SysFont(font_name, font_size)
        # Step 2: Render the font object
        # second arg - smooth edges, always True
        text_box = font.render(string, True, fg_color, bg_color)
        # Step 3: Determine the location of the text_box
        h1 = self.surface.get_height() # window height
        h2 = text_box.get_height() # text_box height
        location = (0, h1-h2)
        # Step 4: Blit (or pin) the text_box on the surface
        self.surface.blit(text_box, location)


class Dot:
    # An object in this class represents a Dot that moves 

    def __init__(self, dot_color, dot_radius, dot_center, dot_velocity, surface):
        # Initialize a Dot.
        # - self is the Dot to initialize
        # - color is the pygame.Color of the dot
        # - center is a list containing the x and y int
        #   coords of the center of the dot
        # - radius is the int pixel radius of the dot
        # - velocity is a list containing the x and y components
        # - surface is the window's pygame.Surface object

        self.color = pygame.Color(dot_color)
        self.radius = dot_radius
        self.center = dot_center
        self.velocity = dot_velocity
        self.surface = surface

    def move(self):
        # Change the location of the Dot by adding the corresponding 
        # speed values to the x and y coordinate of its center
        # - self is the Dot
        size = self.surface.get_size() # size is a tuple (width, height)
        
        for i in range(0,2): # 0, 1
            self.center[i] = (self.center[i] + self.velocity[i])
            # left edge is similar to the top edge
            # right edge is similar to the bottom edge
            if self.center[i] <= self.radius or self.center[i] + self.radius >= size[i]:
                self.velocity[i] = -self.velocity[i]

    def draw(self):
        # Draw the dot on the surface
        # - self is the Dot

        pygame.draw.circle(self.surface, self.color, self.center, self.radius)
        
    def randomize(self):
        # Randomize the coordinates of the dot
        # - self is the Dot
        # a --> self.radius
        # c --> self.radius
        # b --> width - self.radius
        # d --> height - self.radius
        # size is a tuple of (width, height)
        size = self.surface.get_size()
        self.center[0] = random.randint(self.radius, size[0] - self.radius) # x
        self.center[1] = random.randint(self.radius, size[1] - self.radius) # y
        
    # detecting collision between two dots
    # self - one of the dots
    # other_dot - second dot
    def collide(self, other_dot, gap = 0):
        distance_x = self.center[0] - other_dot.center[0]
        distance_y = self.center[1] - other_dot.center[1]
        distance = math.sqrt(distance_x ** 2 + distance_y ** 2) # import math
        return distance <= self.radius + other_dot.radius + gap # one-liner

main()