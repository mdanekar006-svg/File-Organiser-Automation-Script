
import os
import shutil
import logging
import argparse
from pathlib import Path

# File categories and extensions
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".ppt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Programs": [".py", ".cpp", ".java", ".c", ".exe"]
}


# Get file category
def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


# Organize files
def organize_files(folder_path, dry_run=False):

    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        print("Invalid folder path!")
        return

    # Setup logging
    log_file = folder / "organizer.log"

    logging.basicConfig(
        filename=str(log_file),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )

    print("\nStarting File Organizer...")
    print("Dry Run:", dry_run)

    # Read files
    for file in folder.iterdir():

        if not file.is_file():
            continue

        if file.name == "organizer.log":
            continue

        category = get_category(file.suffix)

        destination_folder = folder / category
        destination = destination_folder / file.name

        # Avoid duplicate filenames
        count = 1

        while destination.exists():
            destination = destination_folder / (
                f"{file.stem}_{count}{file.suffix}"
            )
            count += 1

        # Dry run mode
        if dry_run:
            print(
                f"[DRY RUN] {file.name} -> {category}"
            )
            continue

        try:
            destination_folder.mkdir(exist_ok=True)

            shutil.move(
                str(file),
                str(destination)
            )

            message = f"Moved {file.name} to {category}"

            print(message)
            logging.info(message)

        except Exception as error:

            message = f"Error moving {file.name}: {error}"

            print(message)
            logging.error(message)

    print("\nFile Organization Completed!")


# Main function
if __name__ == "__main__":

    parser = argparse.ArgumentParser(
        description="File Organizer Automation"
    )

    parser.add_argument(
        "folder",
        help="Folder path to organize"
    )

    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview without moving files"
    )

    args = parser.parse_args()

    organize_files(args.folder, args.dry_run)
