import tkinter
import os
import tempfile
import unittest

from drop_paths import expand_input_paths, parse_drop_paths


class ParseDropPathsTests(unittest.TestCase):
    def test_parses_multiple_braced_paths_with_spaces(self):
        self.assertEqual(
            parse_drop_paths("{C:/A B/file.txt} {D:/C/file.txt}"),
            ["C:/A B/file.txt", "D:/C/file.txt"],
        )

    def test_parses_quoted_paths(self):
        self.assertEqual(
            parse_drop_paths('"C:/A B/file.txt" "D:/C/file.txt"'),
            ["C:/A B/file.txt", "D:/C/file.txt"],
        )

    def test_parses_quoted_windows_paths_with_tcl_escaped_backslashes(self):
        self.assertEqual(
            parse_drop_paths(r'"C:\\A B\\file.txt" "D:\\C\\file.txt"'),
            [r"C:\A B\file.txt", r"D:\C\file.txt"],
        )

    def test_parses_single_path(self):
        self.assertEqual(parse_drop_paths("C:/single.txt"), ["C:/single.txt"])

    def test_preserves_backslashes_in_braced_windows_path(self):
        self.assertEqual(
            parse_drop_paths(r"{C:\A B\file.txt}"),
            [r"C:\A B\file.txt"],
        )

    def test_rejects_malformed_tcl_list(self):
        with self.assertRaises(tkinter.TclError):
            parse_drop_paths("{C:/A B/file.txt")


class ExpandInputPathsTests(unittest.TestCase):
    def test_expands_nested_folder_to_files_and_deduplicates(self):
        with tempfile.TemporaryDirectory() as directory:
            nested = os.path.join(directory, "nested")
            os.mkdir(nested)
            first_file = os.path.join(directory, "first.txt")
            second_file = os.path.join(nested, "second.txt")
            for path in (first_file, second_file):
                with open(path, "w", encoding="utf-8") as file:
                    file.write("content")

            files, errors = expand_input_paths([directory, first_file])

            self.assertEqual(files, [first_file, second_file])
            self.assertEqual(errors, [])

    def test_reports_invalid_paths_and_empty_folders(self):
        with tempfile.TemporaryDirectory() as directory:
            missing = os.path.join(directory, "missing")
            empty = os.path.join(directory, "empty")
            os.mkdir(empty)

            files, errors = expand_input_paths([missing, empty])

            self.assertEqual(files, [])
            self.assertEqual(errors, [missing, "{} (contains no files)".format(empty)])


if __name__ == "__main__":
    unittest.main()
