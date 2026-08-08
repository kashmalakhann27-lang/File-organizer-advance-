# File Organizer

A Python tool that reads all files from a source folder and organizes
them into category subfolders (Images, Documents, PDFs, Others) inside
a destination folder — then generates a summary report of everything
it did.

## Project Overview

This project reads every file in a given source folder, classifies
each one by its extension, and moves it into the matching category
folder inside a destination folder. After organizing, it produces a
`report.txt` summarizing the run: how many files were processed, how
many landed in each category, the full list of moved files, and a
timestamp.

## Features

- Reads all files from a given source folder (`sample_files/` by default)
- Automatically creates category folders — **Images**, **Documents**,
  **PDFs**, **Others** — inside a destination folder (`organized_files/`
  by default) if they don't already exist
- Moves each file into its matching category folder
- Avoids overwriting files with the same name (appends a numeric suffix
  if a conflict is found)
- Generates a summary report (`report.txt`) containing:
  - Total number of files processed
  - Number of files in each category
  - The full list of moved files (and which category each went to)
  - A timestamp of execution
- Handles errors gracefully — a missing source folder or a file that
  can't be moved is reported instead of crashing the program

## Technologies Used

- Python 3 (standard library only: `os`, `shutil`, `datetime`)
- Object-Oriented Programming — all logic lives in the `FileOrganizer` class
- Custom exception handling (`FileOrganizerError`, `SourceFolderNotFoundError`)

## How to Run

```bash
python3 main.py
```

You'll be prompted for a source and destination folder (both default
to `sample_files/` and `organized_files/` if left blank):

```
========== File Organizer ==========
Enter source folder path [default: sample_files]:
Enter destination folder path [default: organized_files]:
```

The script will move every file from the source folder into category
subfolders inside the destination folder, print a summary, and save
the full report to `report.txt`.

## Folder Structure

```
FileOrganizer/
│── main.py               # CLI entry point
│── organizer.py            # FileOrganizer class (core logic)
│── report.txt              # Generated summary report
│── README.md
│── sample_files/           # Example input folder (before organizing)
│── organized_files/        # Output folder (after organizing)
    │── Images/
    │── Documents/
    │── PDFs/
    │── Others/
```

## Category Mapping

| Category   | Extensions |
|------------|------------|
| Images     | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp |
| Documents  | .doc, .docx, .txt, .rtf, .odt, .xls, .xlsx, .ppt, .pptx, .csv |
| PDFs       | .pdf |
| Others     | anything not listed above |

## Notes

- Only files directly inside the source folder are processed —
  subfolders are skipped.
- The `FileOrganizer` class only touches the filesystem when
  `organize()` or `generate_report()` are called; all counting and
  tracking happens in memory in between.
