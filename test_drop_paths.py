import tkinter
import unittest

from drop_paths import parse_drop_paths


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


if __name__ == "__main__":
    unittest.main()
