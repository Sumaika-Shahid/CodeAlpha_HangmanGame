import os
import shutil


source_folder = r"C:/Users/waqas/Pictures"
destination_folder = r"C:/Users/waqas/Desktop/Photos"


# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"Created destination folder: {destination_folder}")

# Count moved files
moved_count = 0

# Loop through all items in the source folder
for file_name in os.listdir(source_folder):
    # Check if file ends with .jpg or .JPG
    if file_name.lower().endswith(".jpg"):
        src_path = os.path.join(source_folder, file_name)
        dest_path = os.path.join(destination_folder, file_name)

        # Move file
        shutil.move(src_path, dest_path)
        moved_count += 1
        print(f"Moved: {file_name}")

# Final message
if moved_count == 0:
    print("No .jpg files found in the source folder.")
else:
    print(f"\n✅ Successfully moved {moved_count} .jpg files!")