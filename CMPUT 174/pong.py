import pygame
from pygame.draw import rect

def main():
    pygame.init()
    pygame.display.set_mode((500, 400))
    pygame.display.set_caption('Pong')   
    w_surface = pygame.display.get_surface() 
    game = Game(w_surface)
    game.play() 
    pygame.quit() 

class Game:
    def __init__(self, surface):
        self.surface = surface
        self.bg_color = pygame.Color('black')
        
        self.FPS = 60
        self.game_Clock = pygame.time.Clock()
        self.close_clicked = False
        self.continue_game = True
        
        # Moving elements in the game
        self.small_dot = Dot('white', 8, [250, 200], [6, 2], self.surface)
        self.paddleA = Paddle(50, 175, 10, 50, 'white', self.surface)
        self.paddleB = Paddle(440, 175, 10, 50, 'white', self.surface)

        self.scoreA = 0
        self.scoreB = 0

    def play(self):
        while not self.close_clicked:
            self.handle_events()
            self.draw()            
            if self.continue_game:
                self.update()
                self.decide_continue()
            self.game_Clock.tick(self.FPS)

    def handle_events(self):
    # When specific keys are pressed
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                self.close_clicked = True
            elif event.type == pygame.KEYDOWN:
                self.handle_key_down(event)
            elif event.type == pygame.KEYUP:
                self.handle_key_up(event)
    
    def handle_key_down(self, event):
    # Players Controllers
        if event.key == pygame.K_q:
            self.paddleA.set_velocity(-10)
        elif event.key == pygame.K_p:
            self.paddleB.set_velocity(-10)
        elif event.key == pygame.K_a:
            self.paddleA.set_velocity(10)
        elif event.key == pygame.K_l:
            self.paddleB.set_velocity(10)
            
    def handle_key_up(self, event):
    # Players not moving
        if event.key == pygame.K_q or event.key == pygame.K_a or event.key == pygame.K_p or event.key == pygame.K_l:
            self.paddleA.set_velocity(0)
            self.paddleB.set_velocity(0)

    def draw(self):
        self.surface.fill(self.bg_color)
        self.small_dot.draw()
        self.draw_line()
        self.draw_scoreA()
        self.draw_scoreB()
        self.paddleA.draw()
        self.paddleB.draw()
        
        if self.continue_game == False:
            self.draw_game_over()
        pygame.display.update()

    def update(self):
        score = self.small_dot.move(self.paddleA, self.paddleB)
        self.paddleA.move()
        self.paddleB.move()

        if score == True:
            self.scoreB = self.scoreB + 1
        elif score == False:
            self.scoreA = self.scoreA + 1
    
    def draw_line(self):
    # Net
        pygame.draw.line(self.surface, 'white', [250, 0], [250, 400], 1)
    
    def decide_continue(self):
    # Until the score 11 hasnt reached, the game will continue
        if self.scoreA == 11:
            self.continue_game = False
        elif self.scoreB == 11:
            self.continue_game = False

    def draw_scoreA(self):
        string = str(self.scoreA)
        font_size = 68
        fg_color = pygame.Color('white')
        font = pygame.font.SysFont('', font_size)
        text_box = font.render(string, True, fg_color)
        location = (20,10)
        self.surface.blit(text_box, location)

    def draw_scoreB(self):
        string = str(self.scoreB)
        font_size = 68
        fg_color = pygame.Color('white')
        font = pygame.font.SysFont('', font_size)
        text_box = font.render(string, True, fg_color)
        location = (450,10)
        self.surface.blit(text_box, location)
    
    def draw_game_over(self):
        string = 'Game Over'
        font_size = 100
        fg_color = pygame.Color('Yellow')
        font = pygame.font.SysFont('', font_size)
        text_box = font.render(string, True, fg_color, None)
        location = (60 , 170)
        self.surface.blit(text_box, location)

class Paddle:
    def __init__(self, x, y, width, height, color, surface):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = pygame.Color(color)
        self.surface = surface
        self.v_velocity = 0
        
    def move(self):
        self.rect.move_ip(0, self.v_velocity)
        if self.rect.bottom >= self.surface.get_height():
            self.rect.bottom = self.surface.get_height()
        elif self.rect.top <= 0:
            self.rect.top = 0

    def set_velocity(self, distance):
        self.v_velocity = distance
        
    def draw(self):
        pygame.draw.rect(self.surface, self.color, self.rect)

class Dot(Paddle):
    def __init__(self, dot_color, dot_radius, dot_center, dot_velocity, surface):
        self.color = pygame.Color(dot_color)
        self.radius = dot_radius
        self.center = dot_center
        self.velocity = dot_velocity
        self.surface = surface
        
    def move(self, paddleA, paddleB):
        size = self.surface.get_size()
        
        self.center[0] = (self.center[0] + self.velocity[0])
        self.center[1] = (self.center[1] + self.velocity[1])
        # left edge bounce return True for Player B to get the score
        if self.center[0] <= self.radius:
            self.velocity[0] = -self.velocity[0]
            return True
        # top edge bounce
        elif self.center[1] <= self.radius:
            self.velocity[1] = -self.velocity[1]
        # right edge bounce return True for Player A to get the score
        elif self.center[0] + self.radius >= size[0]:
            self.velocity[0] = -self.velocity[0]
            return False
        # bottom edge bounce
        elif self.center[1] + self.radius >= size[1]:
            self.velocity[1] = -self.velocity[1]

        # Paddle Bounce
        if pygame.Rect.collidepoint(paddleA.rect, self.center[0], self.center[1]):
            if self.velocity[0] < 0:
                self.velocity[0] = -self.velocity[0]
        if pygame.Rect.collidepoint(paddleB.rect, self.center[0], self.center[1]):
            if self.velocity[0] > 0:
                self.velocity[0] = -self.velocity[0]

    def draw(self):        
        pygame.draw.circle(self.surface, self.color, self.center, self.radius)


main()