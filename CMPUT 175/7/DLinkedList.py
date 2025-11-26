
class DLinkedListNode:
    # An instance of this class represents a node in Doubly-Linked List
    def __init__(self,initData,initNext,initPrevious):
        self.data = initData
        self.next = initNext
        self.previous = initPrevious
        
        if initNext != None:
            self.next.previous = self
        if initPrevious != None:
            self.previous.next = self
            
    def getData(self):
        return self.data
    
    def setData(self,newData):
        self.data = newData
        
    def getNext(self):
        return self.next
    
    def getPrevious(self):
        return self.previous
    
    def setNext(self,newNext):
        self.next = newNext
        
    def setPrevious(self,newPrevious):
        self.previous = newPrevious


class DLinkedList:
    # An instance of this class represents the Doubly-Linked List
    def __init__(self):
        self.__head=None
        self.__tail=None
        self.__size=0        
           
    def search(self, item):
        current = self.__head
        found = False
        while current != None and not found:
            if current.getData() == item:
                found= True
            else:
                current = current.getNext()
        return found
        
    def index(self, item):
        current = self.__head
        found = False
        index = 0
        while current != None and not found:
            if current.getData() == item:
                found= True
            else:
                current = current.getNext()
                index += 1
        if not found:
                index = -1
        return index        
         
    def add(self, item):
        """
        Adds a new node to the head of the list.
        Input/s:    item
        Return/s:   None
        """
        # item = str(item) # For integer inputs
        new_node = DLinkedListNode(item,self.__head,None)
        if self.__head:
            self.__head.setPrevious(new_node)
        self.__head = new_node
        self.__size += 1
        
    def remove(self, item):
        """
        Removes the first element in the list that is equal to item.
        Input/s:    item(string/int)
        Return/s:   None
        """
        # item = str(item) # For integer inputs
        current = self.__head

        found = False
        while current != None and not found:
            # print(type(current.getData()), type(item))
            if current.getData() == item:
                found = True
            else:
                prev = current
                current = current.getNext()

        if found:
            if current.getNext() == None:
                next = None
            else:
                next = current.getNext()
                next.setPrevious(prev)
            prev.setNext(next)
            self.__size -= 1
        
    def append(self, item):
        """
        Adds a new node to the tail of the list.
        Input/s:    item(string/int)
        Return/s:   None
        """
        # item = str(item)
        new_node = DLinkedListNode(item, None, None)
        if self.__head == None:
            self.__head=new_node
        else:
            current = self.__head
            while current.getNext() != None:
                current = current.getNext()        
            current.setNext(new_node)
        self.__tail = new_node
        self.__size += 1
        
    def insert(self, pos, item):
        """
        adds a new node (containing the item as its data) at the given position in the list.
        Input/s:    pos(int), item(string/int)
        Return/s:   None
        """
        item = str(item)
        assert type(pos) == int, "User entered a non-integer input."
        if pos == 0:
            self.add(item)
        else:
            assert pos >= 0, "User entered a negative number."
            new_node = DLinkedListNode(item, None, None)
            current = self.__head
            counter = 0
            while pos != counter:
                prev = current
                current = current.getNext()
                counter += 1
            prev.setNext(new_node)
            new_node.setPrevious(prev)
            new_node.setNext(current)
            current.setPrevious(new_node)
            self.__size += 1
        
    def pop1(self):
        """
        Pops and returns the last node.
        Input/s:    None
        Return/s:   last_val(last value of the list)
        """
        assert self.__head, 'List is empty'
    
        current = self.__head
        if self.__size == 1: # Only node left in the list
            last_val = current.getData()
            current.setPrevious(None)
            current.setNext(None)
            self.__head = self.__tail
        else:
            while current.getNext() != None:
                prev = current
                current = current.getNext()
            last_val = current.getData()
            prev.setNext(None)
            prev = self.__tail
        return last_val
    
    def pop(self, pos=None):
        """
        Removes and returns the item in the given position.
        Input/s:    pos(int/None)
        Return/s:   pop_val(value of the pos entered)
        """
        assert (type(pos) == int or pos == None), "User entered a non-integer input."
        if (pos == None) or (pos == self.__size - 1) :
            pop_val = self.pop1()
        else:
            assert pos >= 0, "User entered a negative number."
            assert pos <= self.__size, "User entered a position outside the list."
            current = self.__head
            counter = 0
            while pos != counter:
                prev = current
                current = current.getNext()
                counter += 1
            pop_val = current.getData()
            next = current.getNext()
            prev.setNext(next)
            next.setPrevious(prev)
        self.__size -= 1
        return pop_val
        
    def searchLarger(self, item):
        """
        Returns the position of the first element that is larger than item, or -1 if there is no larger item.
        Input/s:    item(int)
        """
        current = self.__head
        counter = 0
        pos = -1
        
        while int(current.getData()) <= item:
            if current.getNext() != None:
                current = current.getNext()
                counter += 1

        pos = counter
        return pos
        
    def getSize(self):
        """
        Input/s:    None
        Return/s:   self.__size
        """
        return self.__size
    
    def getItem(self, pos):
        """
        Gets the item at the given position.
        Input/s:    pos(int)
        Return/s:   pos_val(value of the pos given)
        """
        assert type(pos) == int, "User entered a non-integer input."
        assert pos <= self.__size, "User entered a position outside the list."

        current = self.__head
        counter = 0
        
        if pos >= 0:
            while counter != pos:
                current = current.getNext()
                counter += 1
        else:
            pos = self.__size+pos
            while counter != pos:
                current = current.getNext()
                counter += 1
        
        return current.getData()
        
    def __str__(self):
        """
        Prints out the values in of the nodes.
        Return/s:   (string of string_List)
        """
        current = self.__head
        string_List = []
        while (current != None):
            string_List.append(str(current.getData()))
            current = current.getNext()
        return ' '.join(string_List)

def test():
                  
    linked_list = DLinkedList()
                    
    is_pass = (linked_list.getSize() == 0)
    assert is_pass == True, "fail the test"
        
    linked_list.add("World")
    linked_list.add("Hello")

    is_pass = (str(linked_list) == "Hello World")
    assert is_pass == True, "fail the test"
              
    is_pass = (linked_list.getSize() == 2)
    assert is_pass == True, "fail the test"
    
    is_pass = (linked_list.getItem(0) == "Hello")
    assert is_pass == True, "fail the test"
    
    is_pass = (linked_list.getItem(1) == "World")
    assert is_pass == True, "fail the test"    
            
    is_pass = (linked_list.getItem(0) == "Hello" and linked_list.getSize() == 2)
    assert is_pass == True, "fail the test"

    is_pass = (linked_list.pop(1) == "World")
    assert is_pass == True, "fail the test"     

    is_pass = (linked_list.pop() == "Hello")
    assert is_pass == True, "fail the test"     

    is_pass = (linked_list.getSize() == 0)
    assert is_pass == True, "fail the test" 
                    
    int_list2 = DLinkedList()

    for i in range(0, 10):
        int_list2.add(i)
    int_list2.remove(1)
    int_list2.remove(3)
    int_list2.remove(2)
    int_list2.remove(0)

    is_pass = (str(int_list2) == "9 8 7 6 5 4")
    assert is_pass == True, "fail the test"

    for i in range(11, 13):
        int_list2.append(i)

    is_pass = (str(int_list2) == "9 8 7 6 5 4 11 12")
    assert is_pass == True, "fail the test"
                
    for i in range(21, 23):
        int_list2.insert(0,i)
    is_pass = (str(int_list2) == "22 21 9 8 7 6 5 4 11 12")
    assert is_pass == True, "fail the test"
                
    is_pass = (int_list2.getSize() == 10)
    assert is_pass == True, "fail the test"    
                    
    int_list = DLinkedList()
                    
    is_pass = (int_list.getSize() == 0)
    assert is_pass == True, "fail the test"                   
                    
    for i in range(0, 1000):
        int_list.append(i)      
    correctOrder = True
            
    is_pass = (int_list.getSize() == 1000)
    assert is_pass == True, "fail the test"            
        
    for i in range(0, 200):
        if int_list.pop() != 999 - i:   
            correctOrder = False

    is_pass = correctOrder
    assert is_pass == True, "fail the test" 
    
    is_pass = (int_list.searchLarger(200) == 201)
    assert is_pass == True, "fail the test" 
     
    int_list.insert(7,801)
    
    is_pass = (int_list.searchLarger(800) == 7)
    assert is_pass == True, "fail the test"
            
    is_pass = (int_list.getItem(-1) == 799)
    assert is_pass == True, "fail the test"
            
    is_pass = (int_list.getItem(-4) == 796)
    assert is_pass == True, "fail the test"
                    
    if is_pass == True:
        print ("=========== Congratulations! Your have finished exercise 2! ============")

                
if __name__ == '__main__':
    test()
