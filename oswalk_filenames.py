import os

#print(f"current working dir is: {os.getcwd()}")
#print(f"Dirs in the list are: {os.listdir()}")

interesting_files = []
for folder,subfolders,files in os.walk(os.getcwd()):
    for file in files:
        if 'test' in file:
            interesting_files.append(file)
print(f"Interesting files are: {interesting_files}")

req_files = []
for folder,subfolders,files in os.walk(os.getcwd()):
    req_files = [file for file in files if 'test' in file]
print(f"Required files are: {req_files}")

'''
Other method:
import os
# files = [i for i in os.listdir(path) if os.path.isfile(os.path.join(path,i))]
files = []
for i in os.listdir(path):
    if os.path.isfile(os.path.join(path,i)):
        files.append(i)
# interesting_files = [i for i in files if 'test' in i]
interesting_files = []
for i in files:
    if 'test' in i:
        interesting_files.append(i)


To shorten a little,

files = []
for i in os.listdir(path):
    if os.path.isfile(os.path.join(path,i)) and 'test' in i:
        files.append(i)

        
So final code, with list-comprehensions is

import os
path = 'C:/'
files = [i for i in os.listdir(path) if os.path.isfile(os.path.join(path,i)) and \
         'test' in i]

'''