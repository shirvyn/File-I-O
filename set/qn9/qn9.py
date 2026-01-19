# write a program to check if two files are identical or not

with open("file1.txt") as f:
    content1 = f.read()

with open("file2.txt") as f:
    content2 = f.read()

if (content1 == content2):
    print("The files are identical")
else:
    print("The files are not identical")
    