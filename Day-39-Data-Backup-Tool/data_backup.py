import os
import shutil

def specify_files():
    files=[]
    print("Enter the file file paths to backup (type 'done' to finish): ")
    while True:
        file_path=input("file:")
        if file_path.lower()=='done':
            break
        if os.path.exists(file_path):
            files.append(file_path)
        else:
            print(f"file path {file_path} does not exist.Please enter a valid path.")
    return files

def backup_files(files,backup_location):
    if not os.path.exists(backup_location):
        os.makedirs(backup_location)
    for file in files:
        try:
            shutil.copy(file,backup_location)
            print(f"Copied {file} to {backup_location}")   
        except Exception as e:
            print(f"Error copying {file}:",e)

def main():
    files=specify_files()
    if not files:
        print("No files specified for backup.Exiting")
        return
    backup_location=input("Enter the backup location:")
    backup_files(files,backup_location)

if __name__=="__main__":
    main()