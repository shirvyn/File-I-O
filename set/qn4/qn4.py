"""A file contains a word "Donke' multiple times. You need to write a program which
replace this word with ##### by updating the same file."""#

word = "Donkey"
with open("file.txt") as f:
    content = f.read()
NewContent = content.replace(word,"#####")
with open("file.txt","w") as f:
    f.write(NewContent)