import os
from datetime import datetime



def write_entry():
    entry=input("Write your diary entry: ")
    timestamp=datetime.now().strftime("%y %m %d %H:%M:%S")
    with open("diary.txt","a" )as file:
        file.write(f"{timestamp}\n{entry}\n\n")

def view_entries():
    if not os.path.exists("diary.txt"):
        print("No diary entries found.")
        return
    with open("diary.txt","r" )as file:
        entries=file.read()
    print("\n---------------Diary Entries-----------------")
    print(entries)

def main():
    while True:
        print("\n Personal Dairy")
        print("\n 1.Write a new entry")
        print("\n 2.View past entries")
        print("\n 3.Exit")

        choice=int(input("Enter your choice(1/2/3):"))
        if choice==1:
            write_entry()
        elif choice==2:
            view_entries()
        elif choice==3:
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    main()