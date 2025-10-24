inventory={}

def add_item():
    item=input("Enter the item to be added in the inventory:")
    quantity=int(input(f"Enter the quantity of {item}:"))
    if item in inventory:
        inventory[item]+=quantity
    else:
        inventory[item]=quantity
    print(f"{quantity} of {item} has been added to the inventory")

def display_inventory():
    print("\nCurrent Inventory")
    for item,quantity in inventory.items():
        print(f"{item}:{quantity}")

def remove_item():
    item=input("Enter the name of the item to be removed:").strip().lower()
    if item in inventory:
        del inventory[item]
        print(f"{item} has been removed from the inventory.")
    else:
        print(f"{item} not found in the inventory.")

def update_item():
    item=input("Enter the item to be updated:")
    if item in inventory:
        quantity=int(input(f"Enter the new quantity for {item}:"))
        inventory[item]=quantity
        print(f"Quantity of  {item} has been updated to {quantity}")
    else:
        print(f"{item} not found in the inventory")

def search_item():
    item=input("Enter the item to search:")
    if item in inventory:
        print(f"{item} is in the inventory with quantity:{inventory[item]}")
    else:
        print(f"{item} not found in the inventory")

def main():
    while True:
        print("------------INVENTORY TRACKER---------------")
        print("---------------------------")
        print("1.Add Item")
        print("2.Remove Item")
        print("3.Update Item")
        print("4.Search Item")
        print("5.Display Inventory")
        print("6.Exit")

        print("-------------------------")
        choice=int(input("Enter your choice:"))
        if choice==1:
            add_item()
        elif choice==2:
            remove_item()
        elif choice==3:
            update_item()
        elif choice==4:
            search_item()
        elif choice==5:
            display_inventory()
        elif choice==6:
            break
        else:
            print("Invalid choice.Please try again.")
if __name__=="__main__":
    main()