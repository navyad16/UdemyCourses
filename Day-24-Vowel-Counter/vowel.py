def vowel_count(input_string):
    vowels="aeiouAEIOU"
    count=0
    for char in input_string:
        if char in vowels:
            count+=1
    return count

def main():
    print("\n VOWEL COUNTER")
    print("------------------------")
    input_string=input("Enter a string:")
    vowels=vowel_count(input_string)
    print("The no.of vowels in the string is:",vowels)
        
if __name__=="__main__":
    main()