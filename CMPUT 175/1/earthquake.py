def main():
    # filename = 
    # with open("earthquake.txt", 'r') as data_file:
    #     data = [int(x) for x in data_file.read().splitlines()]
    listData = []

    with open("earthquake.txt",'r') as data:
        # reading each line    
        for line in data:
            # reading each word        
            for word in line.split():
                # displaying the words           
                listData.append(word)
    
    i = 0
    num_rows = 13
    num_columns = 7 # As per indicated in the instruction that there's gonna be 7 different types of data
    listTable = []

    # for line in data:
    #     if line != "\n":
    #         num_rows += 1
    
    for row_index in range(num_rows):
        row = []
        for column_index in range(num_columns):
            row.append(listData[i])
            i += 1
        listTable.append(row)

    print(*listTable)

main()

"""
Looked up how to read the number of lines in the text file at https://www.kite.com/python/answers/how-to-get-a-line-count-of-a-file-in-python


Submitted by: Kenji Louise Chiang
Email: kenjilou@yualberta.ca
CMPUT 175
"""