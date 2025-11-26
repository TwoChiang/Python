#----------------------------------------------------
# Lab 4: Web browser simulator
# Purpose of program:
#
# Author: 
# Collaborators/references:
#----------------------------------------------------

def getAction():
    '''
    Asks for a valid action from the user.

    Inputs: A string from the user, which is either =,<,>,q.
    Returns: A valid string.
    '''
    action = input('Enter = to enter a URL, < to go back, > to go forward, q to quit: ')
    while action != '=' and action != '<' and action != '>' and action != 'q':
        print('Invalid entry.')
        action = input('Enter = to enter a URL, < to go back, > to go forward, q to quit: ')
    return str(action)


def goToNewSite(current, pages):
    '''
    Asks for the URL from the user and then checks
    if there are any pages existing after the current index,
    if so, delete them.

    Inputs: String of URL
    Returns: Integer of the new Index
    '''
    site = str(input('URL: '))
    max = len(pages)
    
    if max > current+1:
        del pages[current+1:max]
    
    pages.append(site)
    current += 1
    
    return current

    
def goBack(current, pages):
    '''
    Checks if the current index is the first one,
    if so, will prompt not allowed,
    else go back previous page.

    Returns: Integer of the Index before.
    '''  
    if current == 0:
        print('Cannot go back.')
        return current
    else:
        return current - 1
    


def goForward(current, pages):
    '''
    Checks if there is an existing next page,
    if so, proceed to next page,
    else, prompt an error message.
    
    Inputs: ?
    Returns: Integer of the Index after.
    '''
    next_page = current + 1
    if (len(pages) - 1) ==  current:
        print('Cannot go forward.')
        return current
    else:
        current += 1
        return current


def main():
    '''
    Controls main flow of web browser simulator
    Inputs: N/A
    Returns: None
    '''    
    HOME = 'www.cs.ualberta.ca'
    websites = [HOME]
    currentIndex = 0
    quit = False
    
    while not quit:
        print('\nCurrently viewing', websites[currentIndex])
        action = getAction()
        
        if action == '=':
            currentIndex = goToNewSite(currentIndex, websites)
        elif action == '<':
            currentIndex = goBack(currentIndex, websites)
        elif action == '>':
            currentIndex = goForward(currentIndex, websites)
        elif action == 'q':
            quit = True

    print('Browser closing...goodbye.')    

        
if __name__ == "__main__":
    main()
    