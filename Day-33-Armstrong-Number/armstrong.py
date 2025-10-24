def is_armstrong_number(number):
    num_str=str(number)
    num_len=len(num_str)
    sum_of_powers=sum(int(digit)**num_len for digit in num_str)
    return number==sum_of_powers

def main():
    while True:
        user_input=input("Enter a number to check if it is Armstromg or ('q' to quit) :")
        if user_input.lower()=='q':
            break
        try:
            num=int(user_input)
            if is_armstrong_number(num):
                print(f"{num} is Armstrong Number.")
            else:
                print(f"{num} is not Armstrong Number.")
        except:
            print("Invalid input.Please enter a valid integer.")
            
if __name__=="__main__":
    main()