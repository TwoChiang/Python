def create_grid(filename):
    # Description: Create a nested list based on the data given in a file.
    i = 0
    grid = []
    
    # Opens the file and closes it as per lecture last Nov.16
    with open(filename, 'r') as data_file:
        data = [int(x) for x in data_file.read().splitlines()]
    
    # Gets the first two data, since those would be the corresponding rows and columns
    # Deletes it afterwards
    num_rows, num_columns = data[0:2]
    del data[0:2]

    # Splits the data into corresponding rows, and place it in the list grid
    # i variable will serve as the counter of the data inside the file
    for row_index in range(num_rows):
        row = []
        for column_index in range(num_columns):
            row.append(data[i])
            i += 1
        grid.append(row)

    return grid

def display_grid(grid):
    # Description: Display the grid by printing it to the terminal as seen in the sample run.
    # Prints the grid that starts with "| ", separated by " | ", and ends with "|"
    for row_index in grid:
        print(end='| ')
        print(*row_index, sep=" | ", end=" |\n")

def find_neighbors(row_index, col_index, grid):
    # Description: Find the values of all the neighbors of a particular cell in the grid.

    max_row = len(grid)
    neighbors = []

    # Since we need to get the neighbors surrounding an index
    # Subtract 1 to get the previous row and Add 2 to get the next row
    # Because range(0,2) will get 0 to 1 only
    row_min = row_index - 1 
    row_max = row_index + 2

    # Here sets the min and max of the grid, if row variables will exceed the index.
    if row_min < 0:
        row_min = 0
    elif row_max > max_row:
        row_max = max_row
    
    # After getting the right range of row
    for row in range(row_min, row_max):

        # It's the columns part min and max
        col_min = col_index - 1
        if col_min < 0:
            col_min = 0
        col_max = col_index + 2

        # To check whether the col_count would go out of bounce,
        # If yes, it would just assign the max value for the corresponding column
        if col_max > len(grid[row]):
            col_max = len(grid[row])

        for column in range(col_min, col_max):
            # If statement skips the index you used to find the neighbors
            if row == row_index and column == col_index:
                pass
            else:
            # Appends the surround neighbors of the corresponding index
                neighbors.append(grid[row][column])

    return neighbors

def fill_gaps(grid):
    # Description: Create a new two-dimensional list that is identical to the original,
    # but with all zero-cells replaced with the average of their neighbors.
    # You should be calling find_neighbors(row_index, col_index, grid)
    # on each zero-cell in order to help you calculate the average of all neighbors.

    for row in range(len(grid)):
        for i in grid[row]:
            # If statement replaces the 0's in the grid with the average of its neighbors 
            if i == 0:
                column = grid[row].index(0)
                new_value = find_average(find_neighbors(row,column,grid))
                grid[row][column] = new_value
    return grid

def find_max(grid):
    # Description: find and return the maximum house value in all cells in the grid using nested loops
    max_list = []
    for row in range(len(grid)):
    # For loop takes the max values per row, and places it in the max_list
        max_list.append(max(grid[row]))

    # Returns the max of the max_list
    return max(max_list)

def find_average(grid):
    # Description: find and return the average house value in all cells in the grid using nested loops. 
    
    # Takes the sum of the neighbors and then divides it by the length of it
    average = sum(grid)/len(grid)
    return round(average)

def total_average(grid):
    average_per_row_list = []
    for row in range(len(grid)):
    # Takes the average per row of the grid, and appends it in the average_per_row_list
        average_per_row_list.append(sum(grid[row])/len(grid[row]))
    
    # Computes the average of the average_per_row_list
    total_average = sum(average_per_row_list)/len(average_per_row_list)
    return round(total_average)

def main():
    # Create a grid with the given data from a file
    # Display the grid
    # Calculate the average of all neighbors for each missing value in the grid. Call fill_gaps() to create a second, updated grid. This new grid will be identical to the original, but all zero-cells will be replaced
    # Display the updated grid
    # Display the average of all cells in the grid
    # Display the maximum number of all cells in the grid
    grid = create_grid('data_2.txt')
    print("This is our grid:")
    display_grid(grid)
    new_grid = fill_gaps(grid)
    print('\nThis is our newly calculated grid:')
    display_grid(new_grid)
    print('\nSTATS')
    print('Average housing price in this area is: ',total_average(new_grid))
    print('Maximum housing price in this area is: ',find_max(new_grid))
main()


"""
Sources:
https://www.geeksforgeeks.org/print-without-newline-python/
https://www.tutorialspoint.com/python/list_max.htm
https://stackoverflow.com/questions/3525953/check-if-all-values-of-iterable-are-zero/3526286
https://www.geeksforgeeks.org/find-average-list-python/

SUBMITTED BY:
KENJI LOUISE CHIANG
kenjilou@ualberta.ca
"""