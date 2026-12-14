
import os
import shutil

# Source folder
source_folder = "Test_Files"

# File categories
file_types = {
    "Documents": [".pdf", ".docx", ".txt"],
    "Images": [".jpg", ".jpeg", ".png"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Archives": [".zip", ".rar"],
    "Code": [".py", ".java", ".html", ".css", ".js"]
}

# Organize files
for filename in os.listdir(source_folder):

    file_path = os.path.join(source_folder, filename)

    if os.path.isfile(file_path):

        file_extension = os.path.splitext(filename)[1].lower()

        for folder, extensions in file_types.items():

            if file_extension in extensions:

                destination_folder = os.path.join(source_folder, folder)

                os.makedirs(destination_folder, exist_ok=True)

                shutil.move(
                    file_path,
                    os.path.join(destination_folder, filename)
                )

                print(f"Moved: {filename} -> {folder}")
                break

print("\nFile organization completed!")
