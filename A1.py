word=input("Enter a word : ")
chr=input("Enter any character to find its occurance: ")
i=0
count=0
while i<len(word):
    if word[i]==chr:
        count+=1
    i+=1
print("The character",chr,"occur",count,"in the word :",word)
