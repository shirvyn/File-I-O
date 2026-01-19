"""Write a program to mine a log file and file out whether it contains "python" or not"""

# with open("log.txt","w") as f:
#     f.write()

word = "python"
with open("log.txt","r") as f:
    content = f.read()

if (word in content):
    print("Python exists in the log")
else:
    print("Python doesn't exist in the log")