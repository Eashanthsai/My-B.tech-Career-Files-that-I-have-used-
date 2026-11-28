import os

old_name = input("Enter the old folder name: ").strip()
new_name = input("Enter the new folder name: ").strip()

if not old_name or not new_name:
    print("Error: Folder names cannot be empty.")
elif os.path.abspath(old_name) == os.path.abspath(new_name):
    print("Error: Old and new folder names are the same.")
elif not os.path.exists(old_name):
    print(f"Error: '{old_name}' does not exist in the current folder.")
elif os.path.exists(new_name):
    print(f"Error: '{new_name}' already exists.")
else:
    try:
        os.rename(old_name, new_name)
        print(f"Folder renamed successfully from '{old_name}' to '{new_name}'")
    except OSError as e:
        print(f"Error: Could not rename the folder. {e}")
