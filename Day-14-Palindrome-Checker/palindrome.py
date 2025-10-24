def main():
    while True:
        print("Palindrone Checker")
        print("1.Check a String")
        print("2.Exit")
        choice=int(input("Enter your choice:"))
        if choice==1:
            user_input=input("Enter a string to check:")
            if user_input==user_input[::-1]:
                print(f"{user_input} is a PALINDROME")
            else:
                print(f"{user_input} is a NOT PALINDROME")
        elif choice==2:
            print("Exiting")
            break
        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()