#----------------------------------------------------
# Lab 5, Exercise 2: Web browser simulator
# Purpose of program:
#
# Author: 
# Collaborators/references:
#----------------------------------------------------

from concurrent.futures.process import _ExceptionWithTraceback
from inspect import stack
from stack import Stack

def getAction():
    '''
    This method asks the user for a valid action(=,<,>,q)
    Else, it would raise an exception of invalid entry
    Inputs: User Input: action
    Returns: string action
    '''
    action = input('Enter = to enter a URL, < to go back, > to go forward, q to quit: ')

    if action != '=' and action != '<' and action != '>' and action != 'q':
        raise Exception("Invalid entry")

    return str(action)

def goToNewSite(current, bck, fwd):
    '''
    This method first pushes the current site in the back stack to save it,
    Then asks the user for the new site/URL, and also checks if the forward stack needs to be cleared.
    Returns the newest site entered by the user.
    Inputs: current, bck, fwd, User Input: site
    Returns: current
    '''
    Stack.clear(fwd)
    Stack.push(bck,current)
    current = str(input('URL: ')) 
    
    return current
    
def goBack(current, bck, fwd):
    '''
    This method pops the last item in the back stack and then stores it as current,
    Then pushes the current site in forward stack to save.
    If not possible, returns the same current site
    Inputs: current, bck, fwd
    Returns: current
    '''
    prev = Stack.pop(bck)
    if prev != current:
        Stack.push(fwd,current)
        current = prev
    return current

def goForward(current, bck, fwd):
    '''
    This method first checks if there is a site to go forward to,
    If not, it returns an error message.
    If there is, it pushes the current site in the back stack to save it,
    And then pops an item in the forward stack as the current site.
    Inputs: current, bck, fwd
    Returns: current
    '''    
    if Stack.peek(fwd):
        Stack.push(bck,current)
        current = Stack.pop(fwd)
    return current

def main():
    '''
    Controls main flow of web browser simulator
    Inputs: N/A
    Returns: None
    '''    
    HOME = 'www.cs.ualberta.ca'
    back = Stack()
    forward = Stack()
    
    current = HOME
    quit = False
    
    while not quit:
        print('\nCurrently viewing', current)
        try:
            action = getAction()
            
        except Exception as actionException:
            print(actionException.args[0])
            
        else:
            if action == '=':
                current = goToNewSite(current, back, forward)
            #TO DO: add code for the other valid actions ('<', '>', 'q')
            #HINT: LOOK AT LAB 4
            else:
                try:
                    if action == '<':
                        current = goBack(current, back, forward)
                    elif action == '>':
                        current = goForward(current, back, forward)
                    elif action == 'q':
                        quit = True
                except Exception as actionException:
                    print(actionException.args[0])            
            
    print('Browser closing...goodbye.')    

        
if __name__ == "__main__":
    main()
    