import os
import tkinter as tk
from typing import Iterable, List, Tuple


def parse_drop_paths(drop_data: str) -> List[str]:
    """Parse tkinterdnd2's Tcl-list drop payload into individual paths."""
    return list(tk.Tcl().splitlist(drop_data))


def expand_input_paths(paths: Iterable[str]) -> Tuple[List[str], List[str]]:
    """Return usable file paths and errors from dropped or selected paths."""
    files = []
    errors = []
    seen = set()

    def add_file(file_path: str) -> None:
        normalized_path = os.path.normpath(file_path)
        key = os.path.normcase(os.path.abspath(normalized_path))
        if key not in seen:
            seen.add(key)
            files.append(normalized_path)

    for path in paths:
        if not isinstance(path, str) or not path:
            errors.append(repr(path))
        elif os.path.isfile(path):
            add_file(path)
        elif os.path.isdir(path):
            folder_files = []
            folder_errors = []

            def on_walk_error(error):
                folder_errors.append(
                    "Unable to read directory {}: {}".format(
                        error.filename, error.strerror or error
                    )
                )

            for root, directories, filenames in os.walk(path, onerror=on_walk_error):
                directories.sort()
                for filename in sorted(filenames):
                    file_path = os.path.join(root, filename)
                    if os.path.isfile(file_path):
                        folder_files.append(file_path)
                    else:
                        folder_errors.append(
                            "Unavailable file in {}: {}".format(path, file_path)
                        )

            for file_path in folder_files:
                add_file(file_path)
            errors.extend(folder_errors)
            if not folder_files and not folder_errors:
                errors.append("{} (contains no files)".format(path))
        else:
            errors.append(path)

    return files, errors
