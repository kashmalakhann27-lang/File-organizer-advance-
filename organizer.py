"""
organizer.py
Defines the FileOrganizer class, which reads all files from a source
folder, sorts them into category folders (Images, Documents, PDFs,
Others) inside a destination folder, and can generate a summary
report of everything it did.
"""

import os
import shutil
from datetime import datetime


class FileOrganizerError(Exception):
    """Base exception for FileOrganizer errors."""
    pass


class SourceFolderNotFoundError(FileOrganizerError):
    pass


class FileOrganizer:
    """Organizes files from a source folder into category subfolders."""

    CATEGORY_MAP = {
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
        "Documents": [".doc", ".docx", ".txt", ".rtf", ".odt", ".xls",
                       ".xlsx", ".ppt", ".pptx", ".csv"],
        "PDFs": [".pdf"],
    }
    OTHERS_CATEGORY = "Others"

    def __init__(self, source_folder, destination_folder):
        self.source_folder = source_folder
        self.destination_folder = destination_folder

        if not os.path.isdir(self.source_folder):
            raise SourceFolderNotFoundError(
                f"Source folder not found: '{self.source_folder}'"
            )

        # Tracking data used for the summary report
        self.total_processed = 0
        self.category_counts = {}
        self.moved_files = []  # list of (original_name, category)
        self.errors = []

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------
    def _get_category(self, filename):
        """Return the category name for a given filename's extension."""
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        for category, extensions in self.CATEGORY_MAP.items():
            if ext in extensions:
                return category
        return self.OTHERS_CATEGORY

    def _ensure_folder(self, folder_name):
        """Create the category folder (inside destination_folder) if needed."""
        folder_path = os.path.join(self.destination_folder, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        return folder_path

    @staticmethod
    def _resolve_conflict(dest_path):
        """Avoid overwriting a file with the same name at the destination."""
        if not os.path.exists(dest_path):
            return dest_path
        base, ext = os.path.splitext(dest_path)
        counter = 1
        new_path = f"{base}_{counter}{ext}"
        while os.path.exists(new_path):
            counter += 1
            new_path = f"{base}_{counter}{ext}"
        return new_path

    # ------------------------------------------------------------------
    # Core operation
    # ------------------------------------------------------------------
    def organize(self):
        """
        Read all files from the source folder and move each one into
        its category subfolder inside the destination folder. Returns
        the category_counts dict.
        """
        os.makedirs(self.destination_folder, exist_ok=True)

        try:
            entries = os.listdir(self.source_folder)
        except OSError as e:
            raise FileOrganizerError(f"Could not read source folder: {e}")

        for entry in entries:
            full_path = os.path.join(self.source_folder, entry)

            if os.path.isdir(full_path):
                continue  # only process files, not subfolders

            try:
                category = self._get_category(entry)
                dest_folder = self._ensure_folder(category)
                dest_path = os.path.join(dest_folder, entry)
                dest_path = self._resolve_conflict(dest_path)

                shutil.move(full_path, dest_path)

                self.total_processed += 1
                self.category_counts[category] = self.category_counts.get(category, 0) + 1
                self.moved_files.append((entry, category))
            except (OSError, shutil.Error) as e:
                self.errors.append(f"Could not move '{entry}': {e}")

        return self.category_counts

    # ------------------------------------------------------------------
    # Report generation
    # ------------------------------------------------------------------
    def generate_report(self, report_path="report.txt"):
        """Write a summary report of the most recent organize() run."""
        lines = []
        lines.append("=" * 50)
        lines.append("           FILE ORGANIZER SUMMARY REPORT")
        lines.append("=" * 50)
        lines.append(f"Source Folder:      {self.source_folder}")
        lines.append(f"Destination Folder: {self.destination_folder}")
        lines.append(f"Total Files Processed: {self.total_processed}")
        lines.append("")
        lines.append("Files per Category:")
        if self.category_counts:
            for category, count in self.category_counts.items():
                lines.append(f"   - {category}: {count}")
        else:
            lines.append("   (No files were processed)")
        lines.append("")
        lines.append("List of Moved Files:")
        if self.moved_files:
            for filename, category in self.moved_files:
                lines.append(f"   - {filename} -> {category}/")
        else:
            lines.append("   (No files were moved)")

        if self.errors:
            lines.append("")
            lines.append("Errors Encountered:")
            for err in self.errors:
                lines.append(f"   - {err}")

        lines.append("")
        lines.append(f"Timestamp of Execution: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("=" * 50)

        report_text = "\n".join(lines)
        try:
            with open(report_path, "w", encoding="utf-8") as f:
                f.write(report_text)
        except OSError as e:
            raise FileOrganizerError(f"Could not write report file: {e}")

        return report_text
