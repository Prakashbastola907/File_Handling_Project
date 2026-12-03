from pathlib import Path
import os
def reading_file_folder():
    path = Path('')
    items= list(path.rglob('*'))
    for i, items in enumerate(items):
        print(f"{i+1} :{items}")
    


def creating_file():
    try:
        reading_file_folder()
        name = input("Please tell your file name :-")
        p=Path(name.strip())
        if not p.exists():
            with open(p,"w") as fs:
                data =input("What you want to write in this file ? ")
                fs.write(data)
            print("File Created Successfully ")
        else:
            print("This file is already exits")
    except Exception as err:
        print(f"Somthing went wrong due to {err}")

def readingfile():
    try:
        reading_file_folder()
        name = input("Tell which file you want to read")
        p = Path(name)
        if p.exists() and p.is_file:
            with open(p,"r") as fs:
                data = fs.read()
                print(data)
            print("File Readed Successfully")
        else:
            print("Invalid file ! ")
    except Exception as err:
        print(f"You have a problem due to this {err} Error")


def updating_file():
    try:
        reading_file_folder()
        name = input("Which file you want to upadate ? ")
        p =Path(name)
        if p.exists() and p.is_file():
            with open(p,"a") as fs:
                data = input("Now you can update the file as append mode ")
                fs.write(data)
            print("File updated successfully ")
        else:
            print("Invalid file !")
    except Exception as err:
        print(f"There was a problem due to {err}")

def deleting_file():
    try:
        reading_file_folder
        name =input("Tell me which file you want to delete")
        p = Path(name)
        if p.exists and p.is_file:
            os.remove(p)
            print("File deleted successfully ")
        else:
            print("File not exist ")
    except Exception as err:
        print(f"As error occured due to the {err}")
    

    
    
    
    
while True:


    print("Press 1 for creating a file :- ")
    print("Press 2 for reading a file :- ")
    print("Press 3 for updating a file :- ")
    print("Press 4 for deleting  a file :- ")

    num = int(input("Choose what you want "))
    if num ==1:
        creating_file()
    elif num==2:
        readingfile()
    elif num==3:
        updating_file()
    elif num==4:
        deleting_file()
    else:
        print("Invalid Number :")