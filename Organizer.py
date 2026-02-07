import os
import shutil
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox

def organize_my_laptop(target_directory):
    # Mapping of categories to their file extensions
    FILE_CATEGORIES = {
        "Games": [".exe", ".msi", ".iso", ".bin"],
        "Movies": [".mp4", ".mkv", ".mov", ".avi", ".wmv"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg", ".bmp"],
        "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx", ".csv"],
        "Music": [".mp3", ".wav", ".flac", ".aac"],
        "Archives": [".zip", ".rar", ".7z", ".tar"]
    }

    # Convert the path to a Python-readable format
    path = Path(target_directory)

    if not path.exists():
        messagebox.showerror("Error", f"The path '{target_directory}' does not exist.")
        return

    # Loop through every file in the folder
    moved_count = 0
    for item in path.iterdir():
        # We only want to move files, not other folders
        if item.is_file():
            extension = item.suffix.lower()
            moved = False

            # Check which category the file belongs to
            for category, extensions in FILE_CATEGORIES.items():
                if extension in extensions:
                    dest_folder = path / category
                    dest_folder.mkdir(exist_ok=True) # Create folder if missing
                    
                    # Move the file into the specific category folder
                    try:
                        shutil.move(str(item), str(dest_folder / item.name))
                        moved_count += 1
                        moved = True
                    except Exception as e:
                        print(f"Error moving {item.name}: {e}")
                    break
            
            # If extension is unknown, put it in "Other_Files"
            if not moved:
                other_folder = path / "Other_Files"
                other_folder.mkdir(exist_ok=True)
                try:
                    shutil.move(str(item), str(other_folder / item.name))
                    moved_count += 1
                except Exception as e:
                    print(f"Error moving {item.name}: {e}")

    return moved_count

if __name__ == "__main__":
    # Hide the main tkinter window
    root = tk.Tk()
    root.withdraw()

    messagebox.showinfo("Organizer", "Select the folder you want to organize.")
    
    user_input = filedialog.askdirectory(title="Select Folder to Organize")
    
    if user_input:
        count = organize_my_laptop(user_input)
        messagebox.showinfo("Success", f"✨ Organized {count} files successfully!")
    else:
        messagebox.showwarning("Cancelled", "No folder selected.")
