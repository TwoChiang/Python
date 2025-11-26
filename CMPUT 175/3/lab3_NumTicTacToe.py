#----------------------------------------------------
# Lab 3: Numerical Tic Tac Toe class
# 
# Author: 
# Collaborators:
# References:
#----------------------------------------------------

from queue import Empty
from tkinter import Grid


class NumTicTacToe:
    def __init__(self):
        '''
        Initializes an empty Numerical Tic Tac Toe board.
        Inputs: none
        Returns: None
        '''       
        self.board = [] # list of lists, where each internal list represents a row
        self.size = 3   # number of columns and rows of board
        
        # populate the empty squares in board with 0
        for i in range(self.size):
            row = []
            for j in range(self.size):
                row.append(0)
            self.board.append(row)
                
                
    def drawBoard(self):
        '''
        Displays the current state of the board, formatted with column and row 
        indicies shown.
        Inputs: none
        Returns: None
        '''       
        counter = 0
        lines = 11*'-'

        # Prints the columns 0 1 2.
        for i in range(self.size):
            print(end = '   ')
            print(i, end='')
        
        # Prints the row number, which is the variable counter,
        # Also prints the value inside the corresponding grid.
        # But if the value is zero, it would print a space instead.
        # secondCounter is used to check and not print '|' if it's the last element in the row.
        for row in self.board:
            print(end = f'\n{counter} ')
            secondCount = 0
            for value in row:
                if value == 0:
                    value = ' '
                if secondCount == 2:
                    print(f' {value} ', end= '')
                else:
                    print(f' {value} ', end= '|')
                secondCount += 1
            if counter == 2:
                print(end= f'\n')
            else:
                print(end= f'\n  {lines}')
            counter += 1

    def squareIsEmpty(self, row, col):
        '''
        Checks if a given square is empty, or if it already contains a number 
        greater than 0.
        Inputs:
           row (int) - row index of square to check
           col (int) - column index of square to check
        Returns: True if square is empty; False otherwise
        '''
        value = True
        # Checks the corresponding index if it't empty.
        if self.board[row][col] != 0:
            value = False
        return value
    
    
    def update(self, row, col, num):
        '''
        Assigns the integer, num, to the board at the provided row and column, 
        but only if that square is empty.
        Inputs:
           row (int) - row index of square to update
           col (int) - column index of square to update
           num (int) - entry to place in square
        Returns: True if attempted update was successful; False otherwise
        '''
        # If square is empty, we then assign the number entered by the player.
        if self.squareIsEmpty(row,col):
            self.board[row][col] = num
            return True
        else:
            return False

    
    def boardFull(self):
        '''
        Checks if the board has any remaining empty squares.
        Inputs: none
        Returns: True if the board has no empty squares (full); False otherwise
        '''
        value = True
        # Goes through elements within a row within the self.board to check if it's full.
        for row in self.board:
            if 0 in row:
                value = False
        return value
        
           
    def isWinner(self):
        '''
        Checks whether the current player has just made a winning move.  In order
        to win, the player must have just completed a line (of 3 squares) that 
        adds up to 15. That line can be horizontal, vertical, or diagonal.
        Inputs: none
        Returns: True if current player has won with their most recent move; 
                 False otherwise
        '''
        win = False
        row_win = self.check_row()
        column_win = self.check_column()
        diagonal_win = self.check_diagonal()
        if row_win or column_win or diagonal_win:
            win = True
        return win

    def check_sum(self, list_squares):
        # Checks the list in the parameter if it sums up to 15.
        # If it does, it will return to True, otherwise False.
        win = False
        total = 0
        for square in list_squares:
            total += square
        if total == 15:
            win = True
        return win

    def check_lists(self, board):
        # Checks the lists of lists of values in parameter if any sums up to 15,
        # By using the check_sum method for each list.
        win = False
        for list_squares in board:
            if self.check_sum(list_squares):
                win = True
        return win

    def check_row(self):
        # Check the rows of the board if any sums up to 15,
        # By using self.board and passing it to check_lists as parameter.
        win = False
        board = self.board
        if self.check_lists(board):
            win = True
        return win
    
    def check_column(self):
        # Checks the columns in the board if any sums up to 15.
        # By using a nested for loop of the column and row,
        # It will store the lists in a list and ask the check_lists method to do its work.
        win = False
        column_list = []
        for col_index in range(self.size):
            column = []
            for row_index in range(self.size):
                square = self.board[row_index][col_index]
                column.append(square)
            column_list.append(column)
        if self.check_lists(column_list):
            win = True
        return win

    def check_diagonal(self):
        # Checks the diagonal values in the board if any sums up to 15,
        # By using a for loop and 'self.size - index - 1' to get the value from the right most or farthest to nearest.
        win = False
        diagonal_list = []
        leftToRight = []
        rightToLeft = []
        for index in range(self.size):
            square = self.board[index][index] # This line loops through and stores the values from top-left to lower-right diagonally.
            leftToRight.append(square)
            square = self.board[index][self.size - index - 1] # This line loops through and stores the values from top-right to lower-left diagonally.
            rightToLeft.append(square)
        # Stores the two list in a single list.
        diagonal_list.append(leftToRight)
        diagonal_list.append(rightToLeft)
        if self.check_lists(diagonal_list):
            win = True
        return win

    
if __name__ == "__main__":
    # TEST EACH METHOD THOROUGHLY HERE
    # suggested tests are provided as comments, but more tests may be required
    
    # start by creating empty board and checking the contents of the board attribute
    myBoard = NumTicTacToe()
    # print(myBoard.board)
    
    # does the empty board display properly?
    myBoard.drawBoard()

    # assign a number to an empty square and display
    # print('\n',myBoard.squareIsEmpty(1,1))

    # try to assign a number to a non-empty square. What happens?
    # print('\n',myBoard.update(0,0,2))
    # print('\n',myBoard.update(1,0,4))
    # print('\n',myBoard.update(2,0,9))
    # myBoard.drawBoard()
    
    # check if the board has a winner. Should there be a winner after only 1 entry?
    # print('\n',myBoard.update(0,0,15))
    # myBoard.drawBoard()

    # check if the board is full. Should it be full after only 1 entry?
    # print('\n',myBoard.boardFull())
    
    # add values to the board so that any line adds up to 15. Display
    
    # check if the board has a winner
    # print('\n',myBoard.isWinner())
    
    # check if the board is full
    # print('\n',myBoard.boardFull())

    # write additional tests, as needed
    

"""
Resources:
Previous exercise(TicTactoe) of my CMPUT174 by Professor Ildar Akhmetov

Learnings:
sep='' print function doesn't work on for loops.

Submitted by: Kenji Louise Chiang
Email: kenjilou@ualberta.ca
CMPUT 175   lab3
"""