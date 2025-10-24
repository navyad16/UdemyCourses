def add():
    id=input("Enetr Customer ID:")
    name=input("Enter Customer Name:")
    addr=input("Enter Customer Address:")
    phoneno=input("Enter Phone Number:")

    row=id + "\t" + name + "\t" + addr + "\t" + phoneno + "\n"
    with open("customer.txt",'a') as f:
        f.write(row)
        print("Record added succesfully")
        f.close()

def delete():
    id=input("Enter Customer Id to delete")
    with open("customer.txt","r") as f:
        all=f.readlines()
        f.close()
    with open("customer.txt","w") as f:
        flag=False
        for data in all:
            d=data.split("\t",1)
            if d[0]!=id:
                f.writelines(data)
            else:
                flag=True
        f.close()
    if flag==True:
        print("Record Deleted Successfully")
    else:
        print("No Record Found.")

def update():
    id=input("Enter Customer Id to be searched:")
    with open("customer.txt","r") as f:
        all=f.readlines()
        f.close()
    with open("customer.txt","w") as f:
        flag=False
        for data in all:
            d=data.split("\t",1)
            if d[0]==id:
                name=input("Enter New Customer Name:")
                addr=input("Enter New Customer Address:")
                phoneno=input("Enter New Phone Number:")
                f.writelines(d[0] + "\t" + name + "\t" + addr + "\t" + phoneno + "\n")
    
                flag=True
            else:
                f.writelines(data)
        f.close()
    if flag==True:
        print("Record Update Successfully")
    else:
        print("No Record found")


def search():
    id=input("Enter Customer Id to be searched:")
    with open("customer.txt","r") as f:
        all=f.readlines()
        f.close()
    with open("customer.txt","w") as f:
        flag=False
        for data in all:
            d=data.split("\t",1)
            if d[0]==id:
                print(data)
        if flag==False:
            print("No Record Found")
        f.close()

def show():
    f=open("customer.txt","r")
    print("ID\t Name \t Address \t PhoneNo")
    print(f.read())

print("Welcome to the Customer Portal.")
while True:
    print('Options:')
    print("1.Add Customer")
    print("2.Delete Customer")
    print("3.Update Customer")
    print("4.Search Customer")
    print("5.Show all Cusomers")
    print("6.Exit")

    ch=int(input("Enter your choice (1/2/3/4/5/6):"))
    if ch==1:
        add()
    elif ch==2:
        delete()
    elif ch==3:
        update()
    elif ch==4:
        search()
    elif ch==5:
        show()
    elif ch==6:
        print("Exit")
        break
    else:
        print("Invalid Option.Please try again")