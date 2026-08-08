"""
main.py
Entry point for Task 2 - File Organizer.
Reads files from a source folder, organizes them by extension into
category folders inside a destination folder, and generates a summary
report.
"""

from organizer import FileOrganizer, FileOrganizerError, SourceFolderNotFoundError


def main():
    print("========== File Organizer ==========")
    source = input("Enter source folder path [default: sample_files]: ").strip() or "sample_files"
    destination = input("Enter destination folder path [default: organized_files]: ").strip() or "organized_files"

    try:
        organizer = FileOrganizer(source, destination)
        counts = organizer.organize()

        if not counts:
            print("\nNo files found to organize.")
        else:
            print("\nOrganizing complete! Summary:")
            for category, count in counts.items():
                print(f"  {category}: {count} file(s) moved")

        report_text = organizer.generate_report("report.txt")
        print("\n" + report_text)
        print("\nReport saved to report.txt")

    except SourceFolderNotFoundError as e:
        print(f"[Error] {e}")
    except FileOrganizerError as e:
        print(f"[Error] {e}")
    except Exception as e:
        print(f"[Unexpected Error] {e}")


if __name__ == "__main__":
    main()
