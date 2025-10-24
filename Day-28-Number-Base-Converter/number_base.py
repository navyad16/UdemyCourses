def decimal_to_binary(decimal_number):
    return bin(decimal_number)[2:]

def decimal_to_hexadecimal(decimal_number):
    return hex(decimal_number)[2:].upper()

def binary_to_decimal(binary_number):
    return int(binary_number,2)

def hexadecimal_to_binary(binary_number):
    return int(binary_number,16)


def main():
    while True:
        print("NUMBER BASE CONVERTER")
        print("--------------------------")
        print("1.Deciml to Binary")
        print("2.Decimal to HexaDecimal")
        print("3.Binary to Decimal")
        print("4.HexaDecimal to Binary")
        print("5.Exit")

        ch=int(input("Enter your choice:"))
        if ch==1:
            decimal_number=int(input("Enter decimal number:"))
            print("Binary:",decimal_to_binary(decimal_number))

        elif ch==2:
            decimal_number=int(input("Enter decimal number:"))
            print("HexaDecimal:",decimal_to_hexadecimal(decimal_number))

        elif ch==3:
            binary_number=input("Enter binary string:")
            print("Decimal:",binary_to_decimal(binary_number))

        elif ch==4:
            hexa_decimal_number=input("Enter Hexa decimal number:")
            print("Binary:",hexadecimal_to_binary(hexa_decimal_number))

        elif ch==5:
            break

        else:
            print("Invalid choice.")

if __name__=="__main__":
    main()

