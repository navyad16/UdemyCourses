def display_menu():
    print("\n VOTING SYSTEM MENU")
    print("------------------------")
    print("1.Vote")
    print("2.View Ressults")
    print("3.Exit")

def vote(options):
    print("\nVoting Options")
    print("-----------------")
    for i, option in enumerate(options, 1):
        print(f"{i}. {option}")
    choice = input("Enter the number of your favourite option: ")
    if choice.isdigit() and 1 <= int(choice) <= len(options):
        return int(choice) - 1
    else:
        print("Invalid choice. Please try again.")
        return None

def display_results(votes,options):
    print("Counting Votes")
    print("Voting Results")
    print("------------------------")
    for i,count in enumerate(votes):
        print(f"{options[i]}:{count} votes.")

def main():
    options=["option 1","option 2"," option 3"]
    votes=[0]*len(options)
    
    while True:
        display_menu()
        choice=int(input("Enter your choice:"))

        if choice==1:
            vote_choice=vote(options)
            if vote_choice is not None:
                votes[vote_choice]+=1
                print("Your vote has been recorded.")

        elif choice==2:
            display_results(votes,options)

        elif choice==3:
            print("Exiting the voting system")
            break
        else:
            print("Invalid option.")
        
if __name__=="__main__":
    main()