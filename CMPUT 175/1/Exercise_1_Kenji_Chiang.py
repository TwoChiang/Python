def get_key(bulbOrder):
    # Gets the name of the bulb ordered, and then turns the first three letters in uppercase, and then uses it as a key for the dictionary.
    orderKey = ""
    for i in range(3):
        orderKey += bulbOrder[i]
    return orderKey.upper()

def main():
    flowerBulb = {
        "DAF": ["daffodil", 0.35],
        "TUL": ["tulip", 0.33],
        "CRO": ["crocus", 0.25],
        "HYA": ["hyacinth", 0.75],
        "BLU": ["bluebell", 0.50]
    }

    # Standing order of Mary. ( 50 daffofil bulbs and 100 tulip bulbs every year).
    maryOrder = {
        "DAF": [50, 17.5],
        "TUL": [100, 33]
    }

    listOrders = []
    listAmount = []

    # Because of the demand, the price of the tulip bulbs increased by 25%.
    bulbOrder = "tulip"
    orderKey = get_key(bulbOrder)
    numOrder = maryOrder[orderKey][0] # Gets the number of amount to be ordered from the dictionary of standing order.
    maryOrder.pop(orderKey) # Deletes the previous standing order, because of the price increase.
    priceChange = flowerBulb[orderKey][1]
    updatedPrice = numOrder * round((priceChange + (priceChange * 0.25)),2)
    flowerBulb[orderKey] = [bulbOrder, updatedPrice]
    maryOrder[orderKey] = [numOrder, flowerBulb[orderKey][1]]

    # A new order from Mary, which is 30 hyacinth bulbs.
    numOrder = 30
    updatedPrice = numOrder * flowerBulb["HYA"][1]
    maryOrder["HYA"] = [numOrder, updatedPrice]
    
    print("You have purchased the following bulbs: ")
    
    # This for loop will first sort the Keys alphabetically,
    # And then loop through the items in the dictionary
    # While looping, it is also appending or inserting values in the two lists, which will be used later for the total.
    for key, value in sorted(maryOrder.items()):
        listOrders.append(value[0])
        listAmount.append(value[1])
        # As indicated, it will print with field width: 5 left-aligned for the "bulb code".
        # It will print with field width: 4 right-aligned for the "number of bulbs".
        # It will print with field width: 6 right-aligned with 2 decimal places for the "subtotal".
        print (f"{key:<5} *{value[0]:>4} = ${value[1]:>6.2f}")
    
    # Used the sum() function to get the total amount for both the number of bulbs and the amount to pay.
    print(f"\nThank you for purchasing {sum(listOrders)} bulbs from Bluebell Greenhouses. Your total comes to $ {sum(listAmount):.2f}. ")
    
main()

"""
Resources:
Looked up how to use dictionaries here at https://www.w3schools.com/python/python_dictionaries.asp
Looked up how to print dictionaries here at https://stackoverflow.com/questions/5904969/how-to-print-a-dictionarys-key
Looked up how to do alignment in printing here at https://stackabuse.com/formatting-strings-with-python/
Looked up how to sort dictionaries here at https://www.geeksforgeeks.org/python-sort-python-dictionaries-by-key-or-value/

Submitted by: Kenji Louise Chiang
Email: kenjilou@ualberta.ca
CMPUT 175   Exercise 1
"""