import os
import shutil
from pathlib import Path

# File extension categories
FILE_CATEGORIES = {
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".pptx", ".xls", ".xlsx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Archives": [".zip", ".rar", ".7z", ".tar"],
    "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css"]
}


def get_category(filename):
    extension = Path(filename).suffix.lower()

    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category

    return "Others"


def organize_files(folder_path):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid directory!")
        return

    files = [
        item for item in folder.iterdir()
        if item.is_file()
    ]

    if not files:
        print("No files found in the directory.")
        return

    print("\nFiles to organize:")
    print("-" * 40)

    for file in files:
        category = get_category(file.name)
        print(f"{file.name} -> {category}")

    confirmation = input("\nDo you want to organize these files? (yes/no): ")

    if confirmation.lower() != "yes":
        print("Operation cancelled.")
        return

    moved_count = 0
    error_count = 0

    for file in files:

        try:
            category = get_category(file.name)
            destination_folder = folder / category

            destination_folder.mkdir(exist_ok=True)

            destination = destination_folder / file.name

            # Avoid overwriting existing files
            if destination.exists():
                stem = file.stem
                extension = file.suffix
                counter = 1

                while destination.exists():
                    destination = destination_folder / f"{stem}_{counter}{extension}"
                    counter += 1

            shutil.move(str(file), str(destination))

            print(f"Moved: {file.name} -> {category}")
            moved_count += 1

        except PermissionError:
            print(f"Permission denied: {file.name}")
            error_count += 1

        except OSError as error:
            print(f"Error moving {file.name}: {error}")
            error_count += 1

    print("\n" + "=" * 40)
    print("       ORGANIZATION SUMMARY")
    print("=" * 40)
    print(f"Total files scanned : {len(files)}")
    print(f"Files moved        : {moved_count}")
    print(f"Errors             : {error_count}")
    print("=" * 40)


if __name__ == "__main__":

    print("=" * 40)
    print(" AUTOMATED FILE ORGANIZER")
    print("=" * 40)

    folder_path = input("Enter folder path to organize: ")

    organize_files(folder_path)