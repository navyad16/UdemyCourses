def generate_acronym(full_name):
    words=full_name.split()
    acronym=''.join(word[0].upper() for word in words) 
    return acronym

def main():
    print("NAME ACROYM GENERATOR")
    while True:
        full_name=input("Enetr full name (or type 'exit' to quit):")
        if full_name.lower()=="exit":
            break
        acronym=generate_acronym(full_name)
        print(f"The acronym for {full_name} is {acronym}:")

if __name__=="__main__":
    main()