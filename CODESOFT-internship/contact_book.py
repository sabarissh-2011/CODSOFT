def contact_book():
    # Structure: {phone_number: {"name": name, "email": email, "address": address}}
    contacts = {}
    
    while True:
        print("--- MAIN MENU ---")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("Enter choice (1-6): ")
        
        # 1. ADD CONTACT
        if choice == '1':
            name = input("Enter name: ")
            phone = input("Enter phone number: ")
            email = input("Enter email address: ")
            address = input("Enter physical address: ")
            
            if phone in contacts:
                print("A contact with this phone number already exists!")
            elif phone == "" or name == "":
                print("Name and Phone number cannot be blank.")
            else:
                contacts[phone] = {"name": name, "email": email, "address": address}
                print("Contact added successfully!")
                
        # 2. VIEW CONTACT LIST
        elif choice == '2':
            print("--- ALL CONTACTS ---")
            if len(contacts) == 0:
                print("No contacts saved yet.")
            for phone in contacts:
                print("Name:", contacts[phone]["name"], "Phone:", phone)
                    
        # 3. SEARCH CONTACT
        elif choice == '3':
            search_query = input("Search by Name or Phone Number: ")
            found = False
            
            for phone in contacts:
                if search_query.lower() in contacts[phone]["name"].lower() or search_query == phone:
                    print("\nContact Found:")
                    print("Name:", contacts[phone]["name"])
                    print("Phone:", phone)
                    print("Email:", contacts[phone]["email"])
                    print("Address:", contacts[phone]["address"])
                    found = True
                    
            if not found:
                print("No matching contact found.")
                
        # 4. UPDATE CONTACT
        elif choice == '4':
            phone = input("Enter the Phone Number of the contact to update: ")
            if phone in contacts:
                print("Leave blank if you do not want to change a field.")
                new_name = input("Enter new name: ")
                new_email = input("Enter new email: ")
                new_address = input("Enter new address: ")
                
                if new_name != "":
                    contacts[phone]["name"] = new_name
                if new_email != "":
                    contacts[phone]["email"] = new_email
                if new_address != "":
                    contacts[phone]["address"] = new_address
                    
                print("Contact updated successfully!")
            else:
                print("Contact not found.")
                
        # 5. DELETE CONTACT
        elif choice == '5':
            phone = input("Enter the Phone Number of the contact to delete: ")
            if phone in contacts:
                contacts.pop(phone)
                print("Contact deleted successfully!")
            else:
                print("Contact not found.")
                
        # 6. EXIT
        elif choice == '6':
            print("Exiting Contact Book")
            break
            
        else:
            print("Invalid choice! Please select a number from 1 to 6.")


contact_book()