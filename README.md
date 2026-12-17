# Files Combiner

## Windows setup and launch

1. Install Python 3.8 or newer from [python.org](https://www.python.org/downloads/windows/). In the installer, enable **Add python.exe to PATH** and include the Tcl/Tk component.
2. Double-click `run_files_combiner.bat` in this folder.

On the first launch, the batch file creates a `.venv` folder beside the application and installs the dependencies listed in `requirements.txt` into that environment only. It then starts Files Combiner with the virtual environment's Python. No PowerShell script or activation policy change is used.

On later launches, the existing `.venv` is reused. Pip checks the requirements and only installs or changes packages when needed. If the Python version used by the existing environment is unsupported, delete this project's `.venv` folder and run the batch file again.

The application uses Python's built-in Tkinter plus `tkinterdnd2` for drag-and-drop support. Drop files or folders onto the list, or use **Add Folder** to choose a folder; folders are expanded recursively and their files are listed individually. **Browse** continues to choose the combined output location. The application reads files as text; adding support for a new file type is not part of setup.
