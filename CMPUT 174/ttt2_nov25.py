# Tic Tac Toe v2

import pygame
import random


# User-defined functions

def main():
    # initialize all pygame modules (some need initialization)
    pygame.init()
    # create a pygame display window
    pygame.display.set_mode((500, 400))
    # set the title of the display window
    pygame.display.set_caption('Tic Tac Toe')   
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

        # === game specific objects
        self.board_size = 3
        self.board = []
        self.player_x = 'X'
        self.player_o = 'O'
        self.turn = self.player_x
        self.filled_count = 0 # number of non-empty (filled) tiles
        self.flashers = [] # a list of tiles to flash
        
        self.create_board() # creating a board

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
                self.handle_mouse_up(event.pos) # pos --> (x, y)
                
    def handle_mouse_up(self, location):
        for row in self.board:
            for tile in row:
                # tile.select() returns True when the click was VALID
                # (i.e., player clicked an empty cell, and we'll change
                # the turn and increment self.filled_count)
                if tile.select(location, self.turn):
                    self.change_turn()
                    self.filled_count += 1
                    
    def change_turn(self):
        if self.turn == self.player_o:
            self.turn = self.player_x
        else:
            self.turn = self.player_o

    def draw(self):
        # Draw all game objects.
        # - self is the Game to draw

        self.surface.fill(self.bg_color) # clear the display surface first
        
        # not self.continue_game? or self.continue_game? (TODO)
        if not self.continue_game:
            tile = random.choice(self.flashers)
            # this violates SW quality requirements!
            # tile.flashing = True 
            tile.flash()
        for row in self.board:
            for tile in row:
                tile.draw()
        pygame.display.update() # make the updated surface appear on the display

    def update(self):
        # Update the game objects for the next frame.
        # - self is the Game to update

        pass

    def decide_continue(self):
        # Check and remember if the game should continue
        # - self is the Game to check

        if self.is_win() or self.is_tie():
            self.continue_game = False
            
    def is_win(self):
        win = False
        row_win = self.is_row_win() # boolean
        column_win = self.is_column_win() # boolean
        diagonal_win = self.is_diagonal_win() # boolean
        if row_win or column_win or diagonal_win:
            win = True
        return win
    
    def is_row_win(self):
        win = False
        list_of_lists_of_tiles = self.board
        if self.contains_list_win(list_of_lists_of_tiles):
            win = True
        return win
    
    def contains_list_win(self, list_of_lists_of_tiles):
        win = False
        for list_of_tiles in list_of_lists_of_tiles:
            if self.is_list_win(list_of_tiles):
                win = True
        return win
    
    # This method works with a simple list
    # No difference (for this method!) where this list came from
    def is_list_win(self, list_of_tiles):
        # if all the tiles in this list_of_tiles are the same
        same = True
        first = list_of_tiles[0]
        for tile in list_of_tiles:
            if not tile.is_equal(first):
                same = False
        if same: # if we found the winning list
            for tile in list_of_tiles:
                self.flashers.append(tile) # these tiles will flash
        return same
    
    def is_column_win(self):
        win = False
        list_of_lists_of_tiles = []
        # This nested loop populates the list_of_lists_of_tiles
        for col_index in range(0, self.board_size):
            column = []
            for row_index in range(0, self.board_size):
                tile = self.board[row_index][col_index]
                column.append(tile)
            # every list in the list_of_lists_of_tiles is a COLUMN
            list_of_lists_of_tiles.append(column)
        if self.contains_list_win(list_of_lists_of_tiles):
            win = True
        return win
        
    
    def is_diagonal_win(self):
        win = False
        list_of_lists_of_tiles = []
        green = []
        red = []
        for index in range(0, self.board_size):
            tile = self.board[index][index]
            green.append(tile)
            # index: 0, self.board_size - index - 1: 3 - 0 - 1: 2 --> [0, 2]
            # index: 1 --> [1, 1]
            # index: 2 --> [2, 0]
            tile = self.board[index][self.board_size - index - 1]
            red.append(tile)
        # two lists: two diagonals
        list_of_lists_of_tiles.append(green)
        list_of_lists_of_tiles.append(red)
        if self.contains_list_win(list_of_lists_of_tiles):
            win = True
        return win
    
    def is_tie(self):
        return self.filled_count == self.board_size ** 2
    
    def create_board(self):
        width = self.surface.get_width() // self.board_size
        height = self.surface.get_height() // self.board_size
        for row_index in range(0, self.board_size): # 0, 1, 2
            row = []
            for col_index in range(0, self.board_size):
                x = col_index * width
                y = row_index * height
                tile = Tile(x, y, width, height, self.surface)
                row.append(tile)
            self.board.append(row)
            
        print(self.board)

class Tile:
    # Parameters that we pass to create each tile: x, y, height, width, surface
    
    def __init__(self, x, y, width, height, surface):
        self.rect = pygame.Rect(x, y, width, height)
        self.surface = surface
        self.content = '' # will be 'X' / 'O'
        self.flashing = False # two states: normal (False) / flashing (True)
        self.border_width = 3
        
    def draw(self):
        color = pygame.Color('white')
        if not self.flashing:
            pygame.draw.rect(self.surface, color, self.rect, width = self.border_width)
        else:
            pygame.draw.rect(self.surface, color, self.rect)
            self.flashing = False
        self.draw_content()
    
    # when I click a tile, I want it to flash once if it's occupied
    # otherwise, I want to put an 'X' there
    # position is a tuple (x, y) --> coordinates of a mouse click
    # valid_click -- a click inside an unoccupied (empty) Tile object
    def select(self, position, current_player):
        valid_click = False
        if self.rect.collidepoint(position):
            if self.content == '':
                self.content = current_player
                valid_click = True
            else:
                self.flashing = True
        return valid_click
        
    def draw_content(self):
        font_size = 133
        fg_color = pygame.Color('white')
        font = pygame.font.SysFont('', font_size)
        text_box = font.render(self.content, True, fg_color)
        d_x = (self.rect.width - text_box.get_width()) // 2
        x = self.rect.x + d_x
        d_y = (self.rect.height - text_box.get_height()) // 2
        y = self.rect.y + d_y
        location = (x, y)
        self.surface.blit(text_box, location)
    
    def is_equal(self, other_tile):
        if self.content == other_tile.content and self.content != '':
            return True
        else:
            return False
        
    def flash(self):
        self.flashing = True

main()