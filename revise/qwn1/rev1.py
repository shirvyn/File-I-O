#read the text from a given file 'poem.txt' and find whether the text contains the word "twinkle"

f = open("poem.txt","r")
content = f.read()
if ("Twinkle" in content):
    print("Twinkle exists in the content")
else:
    print("Twinkle doesn't exist in the content")
f.close()