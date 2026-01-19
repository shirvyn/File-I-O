# write a program to copy a file and then  wipeout the content of the original file using python

with open("file1.txt") as f:
    content = f.read()

with open("file2.txt","w") as f:
    f.write(content)

with open("file1.txt","w") as f:
    f.write("")

