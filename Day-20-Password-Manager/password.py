import os
from cryptography.fernet import Fernet

def generatekey():
    key=Fernet.generate_key()
    with open("secret.key","wb") as f:
        f.write(key)

def load_key():
    return open('secret.key','rb').read()

def encrypt_message(message):
    key=load_key()
    f=Fernet(key)
    return f.encrypt(message.encode())

def decrypt_message(encrypted_message):
    key=load_key()
    f=Fernet(key)
    return f.decrypt(encrypted_message).decode()

def main():
    if not os.path.exists("secret.key"):
        generatekey()
    passwords={}
    while True:
        print("\n PASSWORD GENERATOR")
        print("1.Add New Password")
        print("2.Retrieve a Password")
        print("3.Exit")

        ch=int(input("Enter your choice:"))
        if ch==1:
            service=input("Enter the service:")
            password=input("Enter the password:")

            passwords[service]=encrypt_message(password)

            with open("passwords.txt","a") as f:
                f.write(service+":"+passwords[service].decode()+'\n')
            print("Password added successfully")

        elif ch==2:
            service=input("Enter the service name to retrieve the password:")
            if service in passwords:
                print(f"Password for {service} is :",decrypt_message(passwords[service]))
            else:
                with open("passwords.txt","r") as f:
                    for line in f:
                        stored_service,stored_password=line.strip().split()
                        if stored_service==service:
                            print(f"Password for {service} is :",decrypt_message(stored_password))
                            break
                        else:
                            print("service not found")
        
        elif ch==3:
            break
        else:
            print("Invalid choice.Please try again..")

if  __name__=="__main__":
    main()

