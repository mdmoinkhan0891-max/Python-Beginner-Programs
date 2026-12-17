# prgm with comments line
import os
# slect the directory you want to list the files
path = "C:/"

# it uses the os module to list the files in the specified directory
for item in os.listdir(path):
# print the name of each file in the directory
    print(item)