
import os

# Folder containing files
folder = "D:/Python/files"

# Read all filenames
files = os.listdir(folder)

for filename in files:

    if filename.endswith(".txt"):

        old_path = os.path.join(folder, filename)

        new_name = "renamed_" + filename

        new_path = os.path.join(folder, new_name)

        os.rename(old_path, new_path)

        print(filename, " renamed to ", new_name)

print("Renaming completed!")
