# string = "Ram said that Anmol is a donkey. However, Anmol is not a donkey. Donkey means someone is bad. That means Ram is bad"
#  with open('newfile.txt','w') as f:
#     f.write(string)

Censor_words = ["Donkey".lower(),"Bad".lower()]

with open("newfile.txt","r") as f:
    content = f.read()

for word in Censor_words:
    content= content.replace(word,"#"*len(word))

with open("newfile.txt","w") as f:
    f.write(content)
