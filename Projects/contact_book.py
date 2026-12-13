# store contacts in a dictionary: names as keys, phone numbers as values
# loop a menu: 1 add, 2 search, 3 delete, 4 show all, 5 quit
# write each action as its own function, like add_contact(contacts, name, phone)
# make search ignore capital letters (.lower() or .title())
# don't crash when a name isn't found. Print a friendly message

contacts = {}

def add_contact(contacts, name, phone):
    contacts[name.lower()] = phone

def search_contact(contacts, name):
     return contacts.get(name.lower())

def delete_contact(contacts, name):
   if name.lower() in contacts:
      del contacts[name.lower()]
      return True
   else:
      return False

def show_all(contacts):
   for name, number in contacts.items():
      print(f"{name.title()}: {number}")
      
while True:
   print("1 add, 2 search, 3 delete, 4 show all, 5 quit")
   choice = input("Choose: ")
   if choice == "1":
      name = input("Enter the name: ")
      phone = input("Enter phone number: ")
      if phone.isdigit() and len(phone) == 10:
       add_contact(contacts,name,phone)
      else:
         print("Phone number is not correct")
   elif choice == "2":
      name = input("Enter the name: ")
      result = search_contact(contacts, name)
      if result is None:
         print("Not found")
      else:
         print(result)
   elif choice == "3":
      name = input("Enter the name: ")
      result = delete_contact(contacts, name)
      if result:
         print("Contact deleted")
      else:
         print("Contact not found")
   elif choice == "4":
      show_all(contacts)
   elif choice == "5":
      break
   else:
      print("Invalid choice")


       






