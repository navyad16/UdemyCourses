class SpanishTranslator:
    def __init__(self):
        self.dictionary={
            'hello':'hola',
            'world':'mando',
            'good':'bunno',
            'morning':'mulana',
            'night':'noche',
            'how':'cdno',
            'are':'estas',
            'you':'tu'

        }

    def translate(self,text):
        words=text.split()
        translated_words=[self.dictionary.get(word.lower(),word) for word in words]
        return ''.join(translated_words)
    
def main():
    translator=SpanishTranslator()
    while True:

        print(" Spanish Translator ")
        print("1.Translate text")
        print("2.Exit")

        choice=int(input("Enter your choice:"))

        if choice==1:
            text=input("Enter the text to translate:")
            translated_text=translator.translate(text)
            print("Translated_text:",translated_text)
        elif choice==2:
            print("Exiting the translator")
            break
        else:
            print("Invalid choice.Please try again.")

if __name__=="__main__":
    main()