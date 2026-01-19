#write a program to rename a file to "renamed_by_python.txt"

import os

old_name = "file.txt"
new_name = "renamed_by_python.txt"

os.rename(old_name,new_name)