# 4. Write a python program to print the contents of a directory using the os module.
# Search online for the function which does that. 


import os

# specify the path to the directory you want to inspect
path = "."  # "." means the current working directory
# path = "/path/to/your/directory"  # or give an absolute/relative path

try:
    contents = os.listdir(path)
    print(f"Contents of directory '{path}':")
    for entry in contents:
        print(entry)
except Exception as e:
    print("Error:", e)
