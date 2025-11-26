contacts={}

while True:
    choice=int(input("Operations: \n 1.Add\n 2.Update\n 3.Delete\n 4.View\n 5.Display all\n 6.Quit\n Enter your choice: "))
    #Add contact
    if choice==1:
        name=input("Enter your name: ")
        if name in contacts:
            print("Contact already exists!")
        else:
            email=[]
            count=int(input("Enter how many email to be added: "))
            for i in range(count):
                mail=input("Enter your email id: ")
                email.append(mail)
            phno=[]
            ph=int(input("Enter how many phno to be added: "))
            for num in range(ph):
                phone=int(input("Enter your phno: "))
                phno.append(phone)
            contacts[name]={
                'Email':email,
                'Phone':phno
            }
            print("Added successfully")
    #Update contact
    elif choice==2:
        name=input("Enter contact name to be updated: ")
        if name in contacts:
            update=int(input("1.email\n 2.phone\n 3.Both\n Enter the choice you need to update: "))
            if update==1:
                email=[]
                e=int(input("How many email do you want to change: "))
                for j in range(e):
                    id=input("Enter your email: ")
                    email.append(id)   
                contacts[name]['Email']=email   
            elif update==2:
                phno=[]
                p=int(input("How many phone no do you want to change: "))
                for no in range(p):
                    number=int(input("Enter your phone no: "))
                    phno.append(number)
                contacts[name]['Phone']=phno 
            elif update==3:
                email=[]
                e=int(input("How many email do you want to change: "))
                for j in range(e):
                    id=input("Enter your email: ")
                    email.append(id)  
                contacts[name]['Email']=email 
                phno=[]
                p=int(input("How many phone no do you want to change: "))
                for no in range(p):
                    number=int(input("Enter your phone no: "))
                    phno.append(number) 
                contacts[name]['Phone']=phno
            else:
                print("Invalid Operation!")
            print("Updated successfully!")
        else:
            print("Matching contact does not exist!")
#Delete contact
    elif choice==3:
        name=input("Enter your contact name to be deleted: ")
        if name in contacts:
            del contacts[name]
            print("Deleted successfully!")
        else:
            print("Contact not found!")
#View contact
    elif choice==4:
        name=input("Enter your name of contact to view: ")
        if name in contacts:
            print(f"Name:{name},Email:{email},Phone:{phno}")
        else:
            print("Contact not found!")
#Display all
    elif choice==5:
        if contacts:
            for name in contacts.items():
                print(f"Name:{name},Email:{email},Phone:{phno}")
        else:
            print("No contacts found!")
#Quit
    elif choice==6:
        print("Thankyou")
        break
    else:
        print("Invalid choice please enter a number between 1-6")
            
    







    