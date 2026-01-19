'''Write a program to generate multiplication tables from 2 to 20 and write it to the
different files. Place these files in a folder for a 13 — year old.'''

def generate_table(n):  #create function to make a table
    table = ""          # create an empty string which we are going to fill in later
    for i in range (1,11):   # set the range of the multiplication as i 
        table += f"{n} x {i} = {n*i}\n" # increment the empty string like this 
    with open(f"Tables/Table_{n}","w") as f:  # open and create a file of table_{n} in write mode 
        f.write(table)    #write the generated table of "n" in the created file
 
    
for i in range (2,21):   # set the range of numbers that we want the table of
    generate_table(i)    # generate the tables of the numbers using the function that we created

# Here, n is the parameter and i from generate_table(i) is the argument
    