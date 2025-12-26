import os

filepath = os.getcwd()
for folder, subfolders, files in os.walk(filepath):
    print(f"Current directory is: {folder}")

    for subfolder in subfolders:
        print(f"\n Sub directories are: {subfolder}")
    
    for file in files:
        print(f"\n Files in this directory are: {file}")



        

    