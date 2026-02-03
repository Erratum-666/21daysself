import os

directory_path= '/games'

contents=os.listdir(directory_path)
 
for item in contents:
    print(item)