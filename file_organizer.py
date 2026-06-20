import os
import shutil

def organize_folder(target_directory):
    # Define mapping of file extensions to folder names
    TRACKED_EXTENSIONS = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp'],
        'Documents': ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.pptx'],
        'Audio': ['.mp3', '.wav', '.aac'],
        'Videos': ['.mp4', '.mkv', '.avi'],
        'Archives': ['.zip', '.tar', '.gz', '.rar']
    }

    # Ensure target directory exists
    if not os.path.exists(target_directory):
        print(f"Error: The directory '{target_directory}' does not exist.")
        return

    print(f"Scanning directory: {target_directory}...\n")
    moved_count = 0

    # Iterate through all files in the target directory
    for filename in os.listdir(target_directory):
        file_path = os.path.join(target_directory, filename)

        # Skip directories, we only want to move files
        if os.path.isdir(file_path):
            continue

        # Extract file extension
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Check which category the file belongs to
        moved = False
        for folder_name, extensions in TRACKED_EXTENSIONS.items():
            if extension in extensions:
                # Create the target category folder if it doesn't exist
                destination_folder = os.path.join(target_directory, folder_name)
                os.makedirs(destination_folder, exist_ok=True)

                # Move the file
                shutil.move(file_path, os.path.join(destination_folder, filename))
                print(f"Moved: {filename} -> {folder_name}/")
                moved_count += 1
                moved = True
                break
        
        # Optional: Move unknown files to an 'Others' folder
        if not moved and extension != '':
            destination_folder = os.path.join(target_directory, 'Others')
            os.makedirs(destination_folder, exist_ok=True)
            shutil.move(file_path, os.path.join(destination_folder, filename))
            print(f"Moved: {filename} -> Others/")
            moved_count += 1

    print(f"\nTask Finished! Total files organized: {moved_count}")

if __name__ == "__main__":
    # Change this path to a test folder on your computer to see it work!
    # Example: "C:/Users/YourName/Desktop/TestFolder" or "./test_dir"
    target_dir = "./test_directory"
    
    # Create a dummy folder for testing if it doesn't exist
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
        # Create a few blank dummy files to demonstrate the automation
        open(os.path.join(target_dir, "resume.pdf"), "w").close()
        open(os.path.join(target_dir, "photo.jpg"), "w").close()
        open(os.path.join(target_dir, "song.mp3"), "w").close()
        open(os.path.join(target_dir, "notes.txt"), "w").close()

    organize_folder(target_dir)