todo_list=[]
completed_list=[]

def add_item():
    item=input("Enter the item to add:")
    todo_list.append(item)
    print(f"{item} has been added to the to do list.")

def remove_item():
    index=input("Enter the index of the item to remove:")
    if index.isdigit() and 1<=int(index) <=len(todo_list):
        removed_item=todo_list.pop(int(index)-1)
        print(f"{removed_item} has been removed from the list")
    else:
        print("Invalid index.Please try again.")

def display_list(lst,lst_name):
    print(f"{lst_name}:")
    for index,item in enumerate(lst,start=1):
        print(f"{str(index)}:{item}")

def mark_item_completed():
    index=input("Enter the index of the item to mark as completed.")
    if index.isdigit() and 1<=int(index) <=len(todo_list):
        completed_item=todo_list.pop(int(index)-1)
        print(f"{completed_item} has been marked as completed")
        completed_list.append(completed_item)
    else:
        print("Invalid index.Please try again.")

def main():
    while True:
        print("------------TODO LIST-----------------")
        print("-------------------------------------------")
        print("1.Add Item")
        print("2.Remove Item")
        print("3.Mark item as Completed")
        print("4.Dispaly To Do List")
        print("5.Dispaly Completed List")
        print("6.Exit")

        choice=int(input("Enter your choice:"))
        if choice==1:
            add_item()
        elif choice==2:
            remove_item()
        elif choice==3:
            mark_item_completed()
        elif choice==4:
            display_list(todo_list," To Do List")
        elif choice==5:
            display_list(completed_list,"Completed List")
        elif choice==6:
            break
        else:
            print("Invalid Choice.Please try again.")

if __name__=="__main__":
    main()