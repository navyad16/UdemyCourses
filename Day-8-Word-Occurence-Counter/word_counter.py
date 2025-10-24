def word_occurence_counter(sentence):
    word_counts={}
    words=sentence.split()
    for word in words:
        word=word.lower()
        if word in word_counts:
            word_counts[word]+=1
        else:
            word_counts[word]=1
    return word_counts

def main():
    sentence=input("Enter a sentence to count word occurrences:")
    word_counts=word_occurence_counter(sentence)
    print("\n Word Occurences:")
    for word,count in sorted(word_counts.items()):
        print(f"{word}:{str(count)}")

if __name__=="__main__":
    main()