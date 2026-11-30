# Automated File Organizer & Cleanup Utility

## Project Description
The Automated File Organizer & Cleanup Utility is a Python-based application designed to organize files automatically based on their file extensions. It categorizes files into different folders, helping users keep their directories organized and clean.

## Features
- Automatically detects file extensions.
- Categorizes files into Documents, Images, Videos, Audio, Archives, Code, and Others.
- Creates category folders automatically.
- Moves files into their appropriate folders.
- Prevents overwriting existing files.
- Handles file permission errors.
- Displays a preview before organizing.
- Provides an organization summary.

## Technologies Used
- Python 3
- pathlib
- os
- shutil
- Visual Studio Code

## How to Run
1. Install Python.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

   `py organizer.py`

5. Enter the directory path you want to organize.
6. Review the file preview.
7. Type `yes` to confirm file organization.

## Output
The program automatically creates category folders and moves files into them based on their extensions. It also displays the total number of files scanned, files moved, and errors.

## Safety
The program asks for confirmation before moving files and avoids overwriting existing files.

## Conclusion
This project demonstrates file handling, directory management, exception handling, and automation using Python's standard library.