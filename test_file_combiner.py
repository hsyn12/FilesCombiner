import os
import sys
import tempfile
import tkinter as tk
import types
import unittest
from unittest.mock import patch

from contextlib import contextmanager


@contextmanager
def import_file_combiner_without_tkinterdnd2():
    dnd_module = types.ModuleType("tkinterdnd2")
    dnd_module.DND_FILES = "DND_Files"
    dnd_module.TkinterDnD = types.SimpleNamespace(Tk=None)
    with patch.dict(sys.modules, {"tkinterdnd2": dnd_module}):
        from file_combiner import FileCombinerApp

        yield FileCombinerApp


class FakeListbox:
    def __init__(self, items):
        self.items = list(items)
        self.options = {}

    def delete(self, start, end=None):
        if end == tk.END:
            del self.items[start:]
        else:
            del self.items[start]

    def insert(self, index, value):
        if index == tk.END:
            self.items.append(value)
        else:
            self.items.insert(index, value)

    def configure(self, **options):
        self.options.update(options)

    def curselection(self):
        return ()


class FakeButton:
    def __init__(self):
        self.options = {}

    def configure(self, **options):
        self.options.update(options)


class FileCombinerInputTests(unittest.TestCase):
    def make_app(self, app_class, empty_text):
        app = app_class.__new__(app_class)
        app.paths = []
        app.empty_text = empty_text
        app.listbox = FakeListbox([empty_text])
        app.create_btn = FakeButton()
        app.remove_selected_btn = FakeButton()
        app.clear_all_btn = FakeButton()
        return app

    def test_folder_picker_lists_files_and_enables_create(self):
        with import_file_combiner_without_tkinterdnd2() as app_class:
            with tempfile.TemporaryDirectory() as directory:
                nested = os.path.join(directory, "nested")
                os.mkdir(nested)
                file_path = os.path.join(nested, "file.txt")
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write("content")

                app = self.make_app(app_class, "Drag and drop files or folders here")
                with patch("file_combiner.filedialog.askdirectory", return_value=directory):
                    app.browse_input_folder()

                self.assertEqual(app.paths, [file_path])
                self.assertEqual(app.listbox.items, [file_path])
                self.assertEqual(app.create_btn.options["state"], "normal")
                self.assertEqual(app.remove_selected_btn.options["state"], "disabled")
                self.assertEqual(app.clear_all_btn.options["state"], "normal")

    def test_dropped_folder_lists_files_and_invalid_path_is_reported(self):
        with import_file_combiner_without_tkinterdnd2() as app_class:
            with tempfile.TemporaryDirectory() as directory:
                file_path = os.path.join(directory, "file.txt")
                missing_path = os.path.join(directory, "missing.txt")
                with open(file_path, "w", encoding="utf-8") as file:
                    file.write("content")

                app = self.make_app(app_class, "Drag and drop files or folders here")
                payload = "{{{}}} {{{}}}".format(directory, missing_path)
                with patch("file_combiner.messagebox.showerror") as showerror:
                    app.handle_drop(types.SimpleNamespace(data=payload))

                self.assertEqual(app.paths, [file_path])
                self.assertEqual(app.listbox.items, [file_path])
                self.assertEqual(app.create_btn.options["state"], "normal")
                showerror.assert_called_once()

    def test_invalid_drop_preserves_empty_state_and_disables_create(self):
        with import_file_combiner_without_tkinterdnd2() as app_class:
            app = self.make_app(app_class, "Drag and drop files or folders here")
            with patch("file_combiner.messagebox.showerror") as showerror:
                app.handle_drop(types.SimpleNamespace(data=""))

            self.assertEqual(app.paths, [])
            self.assertEqual(app.listbox.items, [app.empty_text])
            self.assertEqual(app.create_btn.options["state"], "disabled")
            showerror.assert_called_once()


if __name__ == "__main__":
    unittest.main()
