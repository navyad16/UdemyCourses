def generate_initials(full_name):
    name_parts=full_name.strip().split()
    initials=''.join([part[0].upper() for part in name_parts])
    return initials

def main():
    while True:
        print("NAME INITIAL GENERATOR")
        print("1.Generate Initials")
        print("2.Exit")
        
        choice=int(input("Enter your choice:"))
        if choice==1:
            full_name=input("Enter your fullname:")
            initials=generate_initials(full_name)
            print("The initials are: ",initials)
        elif choice==2:
            print("Exciting the choice")
            break
        else:
            print("Invalid choice.Please try again.")

if __name__=="__main__":
    main()