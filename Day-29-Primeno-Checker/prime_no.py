import math

def is_prime(number):
    if number<=1:
        return False
    for i in range(2,int(math.sqrt(number))+1):
        if number%i==0:
            return False
        else:
            return True
        
def main():
    while True:
        try:
            num=int(input("Enter number (or 'q' to quit):"))
            if is_prime(num):
                print(f"{num} is Prime:")
            else:
                print(f"{num} is not Prime")
        except ValueError:
            print(" Please enter a valid integer. ")

    
        if input("Do you want to check another number?:(yes/no)").strip().lower()!='yes':
            break

if __name__=="__main__":
    main()
