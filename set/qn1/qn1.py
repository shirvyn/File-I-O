#read the text from a given file 'poem.txt' and find whether the text contains the word "twinkle"

f = open("poem.txt","r")
read = f.read()
if("Twinkle" in read):
    print("Twinkle is present in the file")
else:
    print("Twinkle is not present in the file")
f.close