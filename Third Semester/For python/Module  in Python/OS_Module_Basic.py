import os

print("Current working directory:", os.getcwd())

# List files and folders in the current directory
print("Files and folders:", os.listdir())

# Create a new folder
folder_name = "demo_folder"
if not os.path.exists(folder_name):
    os.mkdir(folder_name)
    print(f"Folder '{folder_name}' created successfully.")
else:
    print(f"Folder '{folder_name}' already exists.")

# Check if a file or folder exists
print("Does demo_folder exist?", os.path.exists(folder_name))

# Join paths
file_path = os.path.join(folder_name, "sample.txt")
print("Joined path:", file_path)

# Rename the folder
new_folder_name = "demo_folder_renamed"
if os.path.exists(folder_name):
    os.rename(folder_name, new_folder_name)
    print(f"Folder renamed to '{new_folder_name}'.")

# Remove the folder if it is empty
if os.path.exists(new_folder_name):
    os.rmdir(new_folder_name)
    print(f"Folder '{new_folder_name}' removed.")
