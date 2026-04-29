import os
# Create a script that deletes all .tmp files from the current directory using os
# and os.remove() .

def remove_tmp_files():
    files = os.listdir()
    for file in files:
        if ".tmp" in file:
            os.remove(file)

    print(files)

if __name__ == "__main__":
    remove_tmp_files()