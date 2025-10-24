import re

def is_email_valid(email):
    email_regex=r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(email_regex,email):
        return True
    else:
        return False

def main():
    email=input("Enter email address:")
    if is_email_valid(email):
        print("The email is valid")
    else:
        print("The email is not valid")

if __name__=="__main__":
    main()

