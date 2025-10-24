def hex_to_rgb(hex_code):
    hex_code=hex_code.lstrip('a')
    if len(hex_code)!=6:
        raise ValueError("Hex code should be 6 characters long.")
    
    r=int(hex_code[0:2],16)
    g=int(hex_code[2:4],16)
    b=int(hex_code[4:6],16)
    return r,g,b

def main():
    print("Hex to RGB Converter")
    while True:
        hex_code=input("Enter a hex code (or type 'exit' to quit):")
        if hex_code=="exit":
            break
        try:
            r,g,b=hex_to_rgb(hex_code)
            print(f"RGB Value:({r},{g},{b})")
        except ValueError as e:
            print("ERROR:",e)

if __name__=="__main__":
    main()
