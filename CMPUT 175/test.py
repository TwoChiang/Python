def create_books_dict(filename):
    books_dict = {}
    with open(filename,'r') as data:
        for line in data:
            list_Values = []
            column_counter = 0
            for word in line.split('#'):
                if column_counter == 0:
                    key_word = word
                    books_dict[key_word] = ''
                else:
                    if column_counter == 3:
                        word = round(float(word),2)
                    list_Values.append(word)
                column_counter += 1
            books_dict[key_word] = list_Values
    data.close()

    return books_dict

def create_students_dict(filename):
    students_dict = {}
    with open(filename,'r') as data:
        for line in data:
            list_Values = []
            column_counter = 0
            for word in line.rstrip('\n').split(','):
                if column_counter == 0:
                    key_word = word
                    students_dict[key_word] = ''
                else:
                    list_Values.append(word)                
                column_counter += 1
            students_dict[key_word] = list_Values           
    data.close()

    return students_dict

def create_borrowers_table(filename):
    list_borrowers = []
    with open(filename,'r') as data:
        for line in data:
            row =  []
            column_counter = 0
            for word in line.rstrip('\n').split(';'):
                if column_counter == 2 or column_counter == 3:
                    word = int(word)
                row.append(word)
                column_counter += 1
            list_borrowers.append(row)
    data.close()

    return list_borrowers

def translate_date(date):
    month_name = {'01':'Jan','02':'Feb', '03':'Mar', '04':'Apr', '05':'May', '06':'Jun', '07':'Jul', '08':'Aug', '09':'Sep', '10':'Oct', '11':'Nov', '12':'Dec'}
    date = str(date)
    year = '20' + date[0:2]
    month = month_name[date[2:4]]
    day = date[4:6]
    
    return (f'{month} {day}, {year}')

def create_returns_table(filename):
    list_returns = []
    with open(filename,'r') as data:
        for line in data:
            row =  []
            column_counter = 0
            for word in line.rstrip('\n').split(';'):
                if column_counter == 2:
                    word = int(word)
                row.append(word)
                column_counter += 1
            list_returns.append(row)
    data.close()

    return list_returns     

def check_return(borrowers_table, returns_table):
    """
    Returns list of books that was NOT returned
    """
    list_bookID = []
    list_returned = []
    # Check if nareturn na ba yung book by checking the book number in borrow and return files.
    if borrowers_table:
        for book in borrowers_table:
            book_return = False
            for i in range(len(returns_table)): # run thru row
                if book[0] == returns_table[i][0]:
                    book_return = True
                    list_returned.append(book)
            if book_return == False:
                list_bookID.append(book)
    else:
        for i in range(len(returns_table)): # run thru row
            list_returned.append(returns_table[i][0])
        
    return list_bookID, list_returned

def gather_info_tab_one(books_dict, students_dict, list_borrowersID):
    list_all_borrow = []
    for borrower in list_borrowersID:
            row = []
            
            for i in range(len(borrower)): # 0 - 3
                info = ""
                if borrower[i] in students_dict:
                    student_name = students_dict.get(borrower[i])[0] # Returns the name of the student
                    section = students_dict.get(borrower[i])[1]
                if borrower[i] in books_dict:
                    book_title = books_dict.get(borrower[i])[0]# borrower[0] is the book id, and the [0] attached to it refers to the key.
            row.append(student_name)
            row.append(book_title)
            row.append(borrower[3])
            row.append(section)
            list_all_borrow.append(row)
    return list_all_borrow

def gather_info_tab_two(books_dict, students_dict, returns_table, list_returned):
    list_all_dues = []

    for element in returns_table:
        row = []
        counter = 0
        for i in range(len(element)):
            if element[i] in students_dict:
                student_name = students_dict.get(element[i])[0]
                section = students_dict.get(element[i])[1]
            if element[i] in books_dict:
                book_price = books_dict.get(element[i])[2]
                for j in range(len(returns_table)):
                    if element[i] == returns_table[j][0]:
                        index = j
                        book_state = returns_table[j][3]
        row.append(book_state)
        row.append(student_name)
        row.append(book_price)
        row.append(section)
        list_all_dues.append(row)

    return list_all_dues

def separate_sections(list_all_borrow):
    section_list = []
    same_section_list = []

    for i in range(len(list_all_borrow)):
        if i == 0:
            same_section_list.append(list_all_borrow[i])
        elif list_all_borrow[i][-1]==list_all_borrow[i-1][-1]:
            same_section_list.append(list_all_borrow[i])

        elif list_all_borrow[i][-1]!=list_all_borrow[i-1][-1]:
            
            section_list.append(same_section_list)
            same_section_list = []
            same_section_list.append(list_all_borrow[i]) 
        if i == len(list_all_borrow)-1:
            section_list.append(same_section_list)
    return section_list
            

def generate_file(books_dict, students_dict, borrowers_table, returns_table):
    with open('standing.txt', 'w') as new_file:
        list_borrowersID, list_returned = check_return(borrowers_table, returns_table)
        has_dues = False
        list_due = []

        if list_borrowersID:
            list_all_borrow = sorted(gather_info_tab_one(books_dict, students_dict, list_borrowersID), key=lambda x: x[3])
            list_all_due = sorted(gather_info_tab_two(books_dict, students_dict, returns_table, list_returned), key=lambda x: x[3])
            section_list_borrow = separate_sections(list_all_borrow)
            section_list_due = separate_sections(list_all_due)
            limit = 0

            for section in section_list_borrow:
                section_table_one = sorted(section)
                section = section_table_one
                has_table_two = False
                

                for values in section_list_due:
                    if values[0][-1] == section[0][-1]:
                        has_table_two = True
                        table_two_values = values

                num_books = 0
                new_file.write(f'Class {section[0][-1]}\n')
                print(f'Class {section[0][-1]}')
                new_file.write(f"+{'-'*18}+{'-'*37}+{'-'*14}+\n")
                new_file.write(f"| Student Name     | Book{' '*32}| Due Date     |\n")
                new_file.write(f"+{'-'*18}+{'-'*37}+{'-'*14}+\n")
                # Deletes the section in the lists of the list
                for i in range(len(section)):
                    num_books += 1
                    del section[i][-1]
 
                for elements in section:
                    counter = 0
                    for element in elements:
                        # print(end='| ')
                        if counter == 0:
                            if len(element)>16:
                                element = element[0:16]
                            new_file.write(f"| {element}{(16-len(element))*' '} ")
                        elif counter == 1:
                            if len(element)>35:
                                element = element[0:35]
                            new_file.write(f"| {element}{(35-len(element))*' '} |")
                        else:
                            element = translate_date(element)
                            new_file.write(f" {element} |\n")
                        counter += 1
                # new_file.write(table_footer(1, num_books))line =
                space = 13 - len(str(counter))
                new_file.write(f"+{'-'*18}+{'-'*37}+{'-'*14}+\n")
                new_file.write(f"| Total Books{' '*44}|{' '*space}{num_books} |\n")
                print('Total books currently borrowed: ', num_books)
                new_file.write(f"+{'-'*18}+{'-'*37}+{'-'*14}+\n")

                if has_table_two:
                    section = sorted(table_two_values)
                    section_list_due.remove(table_two_values)
                    total_amount = 0
                    not_paid = []

                    # new_file.write(table_header(2))
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    new_file.write('| Student Name     | Due      |\n')
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    # Deletes the section in the lists of the list
                    for i in range(len(section)):
                        del section[i][-1]

                    # Delete paid
                    for i in range(len(section)):
                        if section[i][0] == '2' or section[i][0] == '3':
                            del section[i]
                        else:
                            del section[i][0]

                    for elements in section:
                        counter = 0
                        for element in elements:
                            # new_file.write(end='| ')
                            if counter == 0:
                                if len(element)>16:
                                    element = element[0:16]
                                new_file.write(f"| {element}{(16-len(element))*' '} ")
                            elif counter == 1:
                                if len(str(element))>10:
                                    element = element[0:10]
                                new_file.write(f"| {(8-len(str(element)))*' '}{element} |\n")
                                total_amount += round(float(element),2)

                            counter += 1
                    # new_file.write(table_footer(2, total_amount))
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    space = 8 - len(str(total_amount))
                    new_file.write(f"| Total Books      |{' '*space}${total_amount} |\n")
                    print('Total amount due for books: ', total_amount)
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                elif (limit == len(section_list_borrow)-1) and section_list_due:
                    has_dues = True
                    list_due = section_list_due
                else:
                    new_file.write("\nNo Due\n")
                limit += 1
                print('\n')
        else:
            new_file.write("\nNo Books\n")
            if list_returned:
                list_all_due = sorted(gather_info_tab_two(books_dict, students_dict, returns_table, list_returned), key=lambda x: x[3])
                section_list_due = separate_sections(list_all_due)

                if has_dues:
                    section_list_due = list_due

                for section in section_list_due:
                    section = sorted(section)
                    total_amount = 0
                    not_paid = []

                    new_file.write(f'\nClass {section[0][-1]}')
                    print(f'Class {section[0][-1]}')
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    new_file.write('| Student Name     | Due      |\n')
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    # Deletes the section in the lists of the list
                    for i in range(len(section)):
                        del section[i][-1]
                    
                    # Delete paid
                    for i in range(len(section)):
                        if section[i][0] == '2' or section[i][0] == '3':
                            del section[i]
                        else:
                            del section[i][0]
                    
                    for elements in section:
                        counter = 0
                        for element in elements:
                            # new_file.write(end='| ')
                            if counter == 0:
                                if len(element)>16:
                                    element = element[0:16]
                                new_file.write(f"| {element}{(16-len(element))*' '} ")
                            elif counter == 1:
                                if len(str(element))>10:
                                    element = element[0:10]
                                new_file.write(f"| {(8-len(str(element)))*' '}{element} |\n")
                                total_amount += round(float(element),2)

                            counter += 1
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
                    space = 8 - len(str(total_amount))
                    new_file.write(f"| Total Books      |{' '*space}${total_amount} |\n")
                    print('Total amount due for books: ', total_amount)
                    new_file.write(f"+{'-'*18}+{'-'*10}+\n")
            else:
                new_file.write("\nNo Due\n")
            new_file.write("\n")
            print('\n')
    



def main():
    books_filename = "books.txt"
    students_filename = "students.txt"
    borrowers_filename = "borrowers.txt"
    returns_filename = "returns.txt"
    books_dict = create_books_dict(books_filename)
    students_dict = create_students_dict(students_filename)
    borrowers_table = create_borrowers_table(borrowers_filename)
    returns_table = create_returns_table(returns_filename)
    generate_file(books_dict, students_dict, borrowers_table, returns_table)
main()

"""
Looked up how to remove \n at https://stackoverflow.com/questions/4319236/remove-the-newline-character-in-a-list-read-from-a-file
Looked up how to sort list in a list at https://www.kite.com/python/answers/how-to-sort-a-list-of-lists-by-an-index-of-each-inner-list-in-python

Submitted by: Kenji Louise Chiang
Email: kenjilou@ualberta.ca
CMPUT 175   Assignment 1
"""