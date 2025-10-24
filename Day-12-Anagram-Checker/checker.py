def sanitize_input(input_str):
    return ''.join(input_str.lower().split())

def are_anagram(str1,str2):
    str1=sanitize_input(str1)
    str2=sanitize_input(str2)

    return sorted(str1)==sorted(str2)

def main():
    print("ANAGRAM CHECKER")
    str1=input("Enter your 1st string:")
    str2=input("Enter your 2nd string:")
    if are_anagram(str1,str2):
        print(f"{str1} and {str2} are anagrams")
    else:
        print(f"{str1} and {str2} are not anagrams")

if __name__=="__main__":
    main()