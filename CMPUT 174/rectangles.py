# Rectangles

class Rectangle:
    # a method = a function inside a class
    # the first parameter - ALWAYS self
    # each individual rectangle = OBJECT of this class
    # object = instance of a class
    def __init__(self, x, y, width, height, colour):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.colour = colour
        
    def collide_point(self, point):
        # it returns True if point is in the rectangle
        # False otherwise
        # point is a tuple (x, y)
        # two boolean variables
        within_x_range = point[0] >= self.x and point[0] <= (self.x + self.width)
        within_y_range = point[1] >= self.y and point[1] <= (self.y + self.height)
        if within_x_range and within_y_range:
            return True
        else:
            return False
        
def main():
    # class is a callable!
    blue_rectangle = Rectangle(25, 50, 100, 50, 'blue')
    green_rectangle = Rectangle(200, 100, 50, 100, 'green')
    point = (225, 150)
    print('Testing for the blue rectangle', blue_rectangle.collide_point(point))
    print('Testing for the green rectangle', green_rectangle.collide_point(point))
    

    
main()