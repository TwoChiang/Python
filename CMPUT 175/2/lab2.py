def getInputFile():
    """
    Asks the user to input a filename until valid.
    Returns the valid name of the text file as a string.
    """
    filename = input('Enter the input filename: ')
    while filename.endswith('.txt') == False:
        filename = input('Invalid filename extension. Please re-enter the input filename: ')
    return filename

def decrypt(filename):
    """
    Opens the file that was from the getInputFile method and get the values in it.
    Stores the first line as the cipherKey, and the second as the data to decrypt.
    Transforms the data to lowercase and then splits it into words.
    Calculate the amount to be shifted by the text with the values of the total number of the alphabet, decimal number of the 'a' in the ascii table, and cipherKey.
    Finds the corresponding letter through the calculated shift.
    Prints out the decryptedData.
    """
    # with open(filename, 'r') as data_file:
    with open(filename) as data_file:
        data = [str(x).strip() for x in data_file.read().splitlines()] # Things to keep in mind no.1: leading and/or trailing whitespace that you should strip away before processing the data.
    
    cipherKey = int(data[0])

    encryptedData = data[1].lower() # Things to keep in mind no.3: Your decrypted message should only contain lowercase letters.
    encryptedWords = encryptedData.split()

    decryptedData = ''
    numAlphabet = 26
    ascStart = 97 # Decimal value for 'a' in the ascii table
    
    shift = cipherKey + ascStart
    # ord() gets the corresponding ascii decimal number
    # Subtract the key to the decimal to get the encrypted value
    # Subtract 97 for %mod 26 to work and loop through the lowercase alphabet.
    # Add 97 to get back to the right index or the lowercase alphabet section in the ascii table
    for word in encryptedWords:
        for i in word:
            mapData = (ord(i) - shift)%numAlphabet + ascStart # Things to keep in mind no.4 & 5: The cipher key can be greater than 26. Letters should wrap around.
            decryptedData += chr(mapData)
        decryptedData += ' ' # Things to keep in mind no.2: Your decrypted message should separate each word by a single space.

    print(f'The decrypted message is:\n{decryptedData}')

def encrypt():
    """
    Asks another filename from the user until valid.
    Asks for a message to encrypt, and then a cipher key to use.
    Store the encrypted text in a string.
    Saves the cipher key and the encrypted text in the filename provided, whether an overwrite or not.
    The 1st line would be the cipher key, and the 2nd line would be the message to decrypt.
    """
    filename = getInputFile()

    message = input('Enter a message that you would like to be encrypted: \n').strip()
    cipherKey = input('Please provide a cipher key: ').strip()
    while not cipherKey.isnumeric():
        cipherKey = input('Invalid cipher key. Please provide a valid cipher key: ').strip()

    cipherKey = int(cipherKey)
    
    decryptedData = message.upper()
    decryptedWords = decryptedData.split()

    encryptedData = ''
    numAlphabet = 26
    ascStart = 65 # Decimal value for 'A' in the ascii table

    shift = cipherKey - ascStart

    for word in decryptedWords:
        for i in word:
            mapData = (ord(i) + shift)%numAlphabet + ascStart # Instead of subtracting the shift, we add because its encrypting.
            encryptedData += chr(mapData)
        encryptedData += ' '

    with open(filename, 'w') as new_file:
        new_file.write(f'{cipherKey}\n{encryptedData}')

def main():
    """
    The main method calls all the method mentioned above.
    """
    filename = getInputFile()
    data = decrypt(filename)

    choice = input('\nDo you want to try encrypting a message[y/n]: ')
    if choice == 'y':
        encrypt()

main()

"""
Resources:
Looked up how to check string component at https://www.programiz.com/python-programming/methods/string/endswith
Looked up how to remove space before and after of a string at https://www.journaldev.com/23763/python-remove-spaces-from-string#:~:text=Python%20String%20strip()%20function%20will%20remove%20leading%20and%20trailing%20whitespaces.&text=If%20you%20want%20to%20remove,or%20rstrip()%20function%20instead.
Looked up how ord() works at https://www.geeksforgeeks.org/ord-function-python/
Looked up how ord() works at https://www.w3schools.com/python/ref_func_ord.asp
Watched a youtube video about encrypting/decrypting at https://www.youtube.com/watch?v=JEsUlx0Ps9k


Submitted by: Kenji Louise Chiang
Email address: kenjilou@ualberta.ca
CMPUT 175   lab2
"""