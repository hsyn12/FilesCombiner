import tkinter as tk
from typing import List


def parse_drop_paths(drop_data: str) -> List[str]:
    """Parse tkinterdnd2's Tcl-list drop payload into individual paths."""
    return list(tk.Tcl().splitlist(drop_data))
