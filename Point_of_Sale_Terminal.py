from openpyxl.workbook import Workbook

#allow python to access the excel workbook

from openpyxl import load_workbook 

wb = load_workbook('Point of Sale.xlsx')

#Defining each sheet as a variable

Cl = wb["Customer List"]
In = wb["Invoices"]
Pay = wb["Payments"]
Sal = wb["Sales"]
Pro = wb["Products"]

#Menu function
def menu():
    menu = ("1. Customer List","2. Invoices","3. Payments","4. Sales","5. Products")

    for i in menu:
        print(i)
    answer = input("Welcome to the Point of Sale Terminal, How can I help you?")
    answer = str(answer)
    return answer

#Options function

def options(answer):
    #Can choose to search with different ID's
    if answer == "1":
        options = ("1. Customer ID","2. Go Back")
        print("You can search for customers using")
        for i in options:
            print(i)
        return (answer,input())
    
    elif answer =="2":
        options = ("1. Invoice ID","2. Customer ID","3. Go Back")
        print("You can search for invoices with either")
        for i in options:
            print(i)
        return (answer,input())

    elif answer == "3":
        options = ("1. Payment ID","2. Customer ID","3. Invoice ID","4. Go Back")
        print("You can search for payments using")
        for i in options:
            print(i)
        return (answer,input())

    elif answer == "4":
        options = ("1. Sale ID","2. Customer ID","3. Product ID","4. Go Back")
        print("You can search for sales using")
        for i in options:
            print(i)
        return (answer,input())

    elif answer == "5":
        options = ("1. Product ID","2. Go Back")
        print("You can search for products using")
        for i in options:
            print(i)
        return (answer,input())
#Matches variable is where the results end up
matches = []
#Original code I made for the find function (did not work very well)
#def find(sheet,answer):
#    for row in sheet.iter_rows():
#        for cell in row:
#            if cell.value == answer:
#                global row_value
#                row_value = [c.value for c in sheet[cell.row]]
#                row_value = [v for v in row_value if v is not None]
#                
#     return row_value

def find(sheet, answer):
    global matches
    matches = []
    for row in sheet.iter_rows(values_only=True):  #Returns just the values
        if answer in row:
            #Collect the entire row as a list
            matches.append([v for v in row if v is not None])
    return matches
    
    
    

def grab(options):
    main,sub = options
    main,sub = int(main),int(sub)
#Grabbing from the Customer List Sheet
    if main == 1:
        if sub == 1:
            answer = input("Enter the Customer ID (ex. CUST0000)")
            for i in find(Cl,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99
# 99 is what will tell me that they chose the go back option                   
        elif sub == 2:
            return 99
#Grabbing from the Invoices Sheet
    elif main == 2:
        if sub == 1:
            answer = input("Enter the Invoice ID (ex. INV00000)")
            for i in find(In,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99
        elif sub == 2:
            answer = input("Enter the Customer ID (ex. cust0000)")
            for i in find(In,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99

        elif sub == 3:
            return 99
#Grabbing from the Payments Sheet
    elif main == 3:
        if sub == 1:
            answer = input("Enter the Payment ID (ex. PMT0000)")
            for i in find(Pay,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99
        
            
        elif sub == 2:
            answer = input("Enter the Customer ID (ex. cust0000)")
            for i in find(Pay,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99

        elif sub == 3:
            answer = input("Enter the Invoice ID (ex. INV00000)")
            for i in find(Pay,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99
            
        elif sub == 4:
            return 99
#Grabbing from the Sales Sheet
    elif main == 4:
        if sub == 1:
            answer = input("Enter the Sale ID (ex. SALE0000)")
            for i in find(Sal,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99

        elif sub == 2:
            answer = input("Enter the Customer ID (ex. cust0000)")
            for i in find(Sal,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99

            
        elif sub == 3:
            answer = input("Enter the Product ID (ex. PROD000)")
            for i in find(Sal,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99

        elif sub == 4:
            return 99
#Grabbing from the Products Sheet
    elif main == 5:
        if sub == 1:
            answer = input("Enter the Product ID (ex. PROD000)")
            for i in find(Pro,answer):
                print(i)

            if not matches:
                print("Could not find the ID "+ answer)
                return 99
            
        elif sub == 2:
            return 99


def main():
    while True:
        choice = options(menu())
        result = grab(choice)
        if result == 99:   #User chose "Go Back"
            print("Restarting...")
            continue       
        elif result is None:   
            break           

main()

