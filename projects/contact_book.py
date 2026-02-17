contacts={}

while True:
    print("\nContact Book")
    print("1.Add Contact")
    print("2.View Contact")
    print("3.Update Contact")
    print("4.Delete Contact")
    print("5.Search Contact")
    print("6.Exit")

    choice=input("enter your choice:")

    if choice=="1":
        name=input("Enter contact name:")
        if name in contacts:
            print(f"Contact {name} already exists.")
        else:
            age=int(input("enter contact age: "))
            # validate phone number: digits only and maximum 10 digits
            phone_number=input("enter contact phone number: ")
            while not (phone_number.isdigit() and len(phone_number) <= 10):
                print("Phone number must contain only digits and be at most 10 digits long.")
                phone_number=input("enter contact phone number: ")
            email=input("enter contact email: ")
            contacts[name]={"age": age,"phone_number": phone_number,"email": email}
            print(f"Contact {name} added successfully.")


    elif choice=="2":
        name=input("enter contact name to view:")
        if name in contacts:
            contact=contacts[name]
            print(f"age: {contact['age']}", f"mobile: {contact['phone_number']}", f"email: {contact['email']}")
        else:
            print(f"Contact Not found")
        

    elif choice=="3":
        name=input("Enter contact to update:")
        if name in contacts:
            age=int(input("enter updated age: "))
            phone_number=input("enter updated phone number: ")
            while not (phone_number.isdigit() and len(phone_number) <= 10):
                print("Phone number must contain only digits and be at most 10 digits long.")
                phone_number=input("enter updated phone number: ")
            email=input("enter updated email: ")
            contacts[name]={"age": age,"phone_number": phone_number,"email": email}
            print(f"Contact {name} updated successfully")
        else:
            print("contact not found")

    elif choice=="4":
        name=input("enter contact name to delete:")
        if name in contacts:
            del contacts[name]
            print(f"contact {name} deleted successfully")
        else:
            print("contact not found")


    elif choice=="5":
        name_search=input("enter contact name to search:")
        found=False
        for name,contact in contacts.items():
            if name_search.lower() in name.lower():
                print(f"Found: Name:{name},Age:{contact['age']},Phone Number:{contact['phone_number']},email:{contact['email']}")
                found=True
        if not found:
            print("contact not found")

    elif choice=="6":
        print("Exiting Contact Book,Goodbye!")
        break

    else:
        print("Invalid choice")
