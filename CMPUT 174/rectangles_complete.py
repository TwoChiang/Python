# Rectangles

class Rectangle:
    def __init__(self, x, y, width, height, colour):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour
        
    def collide_point(self, point):
        within_x_range = point[0] >= self.x and point[0] <= (self.x + self.width)
        within_y_range = point[1] >= self.y and point[1] <= (self.y + self.height)
        if within_x_range and within_y_range:
            return True
        else:
            return False
    
    # This method returns ALL FOUR corners of a rectangle
    def get_corners(self):
        top_left = (self.x, self.y)
        top_right = (self.x + self.width, self.y)
        bottom_left = (self.x, self.y + self.height)
        bottom_right = (self.x + self.width, self.y + self.height)
        corners = (top_left, top_right, bottom_left, bottom_right)
        return corners
    
    # self - an object of type Rectangle
    # other - an object of type Rectangle
    def collide_rect(self, other):
        # We need to know the coordinates of the corners
        (self_top_left, self_top_right, self_bottom_left, self_bottom_right) = self.get_corners()
        (other_top_left, other_top_right, other_bottom_left, other_bottom_right) = other.get_corners()
        # bool variables
        self_on_left = self_bottom_right[0] < other_top_left[0]
        self_on_right = other_bottom_right[0] < self_top_left[0]
        self_on_top = self_bottom_right[1] < other_top_left[1]
        self_on_bottom = other_bottom_right[1] < self_top_left[1]
        # check all four cases
        if self_on_left or self_on_right or self_on_top or self_on_bottom:
            return False
        else:
            return True
 
def main():
    blue_rectangle = Rectangle(25, 50, 100, 50, 'blue')
    green_rectangle = Rectangle(200, 100, 50, 100, 'green')
    red_rectangle = Rectangle(125, 175, 100, 125, 'red')
    #point = (225, 150)
    #print('Testing for the blue rectangle', blue_rectangle.collide_point(point))
    #print('Testing for the green rectangle', green_rectangle.collide_point(point))
    
    #print('Corners of the blue rectangle')
    #print(blue_rectangle.get_corners())
    
    #print('Corners of the green rectangle')
    #print(green_rectangle.get_corners())   
    
    #print('Corners of the red rectangle')
    #print(red_rectangle.get_corners())   
    
    print('Test the collide_rect method for the BLUE and RED rectangles')
    print(blue_rectangle.collide_rect(red_rectangle)) # False?
    
    print('Test the collide_rect method for the GREEN and RED rectangles')
    print(green_rectangle.collide_rect(red_rectangle)) # True?

    
main()