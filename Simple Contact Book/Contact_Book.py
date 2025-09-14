contact_list = []

def viewAll():
    print(contact_list)

def addContact(username, phone_no):
    dict1 = {'name' : username, 'phone': phone_no }
    contact_list.append(dict1)

def searchContact(username):
    result = {}
    for contact in contact_list:
       if contact.get("name") == username:
           result = contact  
    return result  
    
    
while(True):
    print("1-View All Contacts")
    print("2-Add new Contact")
    print("3-Search a specific contact")
    print("4-Exit")
    choice = input("Choose one option:")
    
    match choice:
        case '1':
            viewAll()
        case '2':
            username = input("Enter name: ")
            phone_no = input("Enter phone: ")
            addContact(username, phone_no)
        case '3':
            username = input("Enter name: ")
            contact = searchContact(username)
            print(contact)
        case '4':
            break
        case _:
            print("Invalid input")
            
               
            
            