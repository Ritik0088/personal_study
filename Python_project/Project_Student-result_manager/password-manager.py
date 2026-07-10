import random 
import string

passwords={}

try:
    with open("passwords.txt", "r") as f:
        for line in f:
            website,pwd= line.strip().split(":")
            passwords[website]=pwd
except:
    pass
            
def generate_password():
    chars = string.ascii_letters + string.digits + "!@#$%^&()"
    password ="".join(random.choice(chars) for _ in range(8))
    return password

while True:
    print("\n---- Student Manager appp")
    print("1. save password")
    print("2. View passwords")
    print("3. Generate password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        site =input("enter the site name:")
        pwd=input ("enter the password:")

        passwords[site]=pwd
        with open("passwords.tx","a") as file:
            file.write(f"{site}:{pwd}\n")
        print("saved!")   

    elif choice =='2':
        if not passwords:
            print("No passwords found.")
        else:
            for site,pwd in passwords.items():
                print(site,":",pwd)


                

    elif choice == '3':
        generate_password()
        print("Generated password:", generate_password())

    elif choice == '4':
        print("bye!")
        break

    else:
        print("Invalid choice")