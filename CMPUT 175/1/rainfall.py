def create_table(filename):
    listData = []
    listTable = []
    i = 0
    num_rows = 0
    count_columns = 0
    num_columns = 0
    # Section 1: Opens the file and stores every word in a new list called "listData"
    #            Also use a counter to count the number of rows and columns as the for loop runs.
    with open(filename,'r') as data:
        # Reading each line
        for line in data:
            float_counter = 0 # Used this counter to know when to convert word into a float before storing in the list.
            # This if statement counts the number of rows in the text file.
            if line != "\n":
                num_rows += 1

            # Reading each word        
            for word in line.split():
                
                # Store the words in listData
                if float_counter == 1:
                    word = round(float(word),1)

                listData.append(word)
                float_counter += 1
                count_columns += 1

            # While loop to get the column of the first line only since it would be the same for the rest
            while num_columns == 0:
                num_columns = count_columns
    data.close()
    # End of Section 1

    # This for loop groups the corresponding city and rainfall in a list and puts it into a one big list.
    for row_index in range(num_rows):
        row = []
        for column_index in range(num_columns):
            row.append(listData[i])
            i += 1
        listTable.append(row)

    return listTable

def categorize(listTable):
    # Static keys for the program which also corresponds to the categories of the activity.
    categ_dict = {
        "FIF": '',
        "SIX": '',
        "SEV": '',
        "EIG": '',
        "NIN": ''
    }

    # Lists that will be used to store values that is within the corresponding category(range).
    listFif = []
    listSix = []
    listSev = []
    listEig = []
    listNin = []

    # For loop to loop through the data and then store it to the corresponding list(range) it belongs to.
    for i in listTable:
        # Need to use index [1] because index [0] refers to the City.
        valRain = i[1]
        if valRain >= 90:
            listNin.append(i)
        elif valRain >= 80:
            listEig.append(i)
        elif valRain >= 70:
            listSev.append(i)
        elif valRain >= 60:
            listSix.append(i)
        else:
            listFif.append(i)

    # Places the lists in its corresponding dictionary
    categ_dict["FIF"] = sorted(listFif, key=lambda x:x[1])
    categ_dict["SIX"] = sorted(listSix, key=lambda x:x[1])
    categ_dict["SEV"] = sorted(listSev, key=lambda x:x[1])
    categ_dict["EIG"] = sorted(listEig, key=lambda x:x[1])
    categ_dict["NIN"] = sorted(listNin, key=lambda x:x[1])

    return categ_dict

def display_table(categ_dict):
    listVal = []
    
    # Loops through the keys one by one.
    for key in categ_dict.keys():
        # Stores the value of the key, if there is.
        listVal = categ_dict.get(key)

        # Check which key it is, and then prints out the range.
        if key == "FIF":
            print('[50-60 mm)')
        elif key == "SIX":
            print('[60-70 mm)')
        elif key == "SEV":
            print('[70-80 mm)')
        elif key == "EIG":
            print('[80-90 mm)')
        elif key == "NIN":
            print('[90-100 mm]')

        # If the value inside the key is empty, it would skip through and proceed to the next key.
        if listVal:
            # If key is not empty, it would go through each item in the list and prints it out.
            for val in listVal:
                city = val[0].center(25).upper()
                rainfall = val[1]
                print(f"{city}{rainfall:>5}")

def create_file(categ_dict):
    listVal = []
    # 'w' asks for an overwrite option if file already exists, while 'x' sends an error.
    with open('rainfallfmt.txt', 'x') as new_file:
        # Loops through the keys one by one.
        for key in categ_dict.keys():
            # Stores the value of the key, if there is.
            listVal = categ_dict.get(key)

            # Check which key it is, and then prints out the range.
            if key == "FIF":
                new_file.write('[50-60 mm)\n')
            elif key == "SIX":
                new_file.write('[60-70 mm)\n')
            elif key == "SEV":
                new_file.write('[70-80 mm)\n')
            elif key == "EIG":
                new_file.write('[80-90 mm)\n')
            elif key == "NIN":
                new_file.write('[90-100 mm]\n')

            # If the value inside the key is empty, it would skip through and proceed to the next key.
            if listVal:
                # If key is not empty, it would go through each item in the list and prints it out.
                for val in listVal:
                    city = val[0].center(25).upper()
                    rainfall = val[1]
                    new_file.write(f"{city}{rainfall:>5}\n")
    
def main():
    filename = "rainfall.txt"
    listTable = create_table(filename)
    categ_dict = categorize(listTable)
    display_table(categ_dict)
    create_file(categ_dict)

main()

"""
Looked up how to read the number of lines in the text file at https://www.kite.com/python/answers/how-to-get-a-line-count-of-a-file-in-python
Looked up how to sort a list of a list here at https://www.delftstack.com/howto/python/sort-list-of-lists-in-python/
Looked up how to create a file here at https://www.pythontutorial.net/python-basics/python-create-text-file/

Submitted by: Kenji Louise Chiang
Email: kenjilou@ualberta.ca
CMPUT 175   Exercise 2A
"""