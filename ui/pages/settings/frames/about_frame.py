import customtkinter as CTk
import platform

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

ROWS = [
  ("PC Monitor", "version 1.0"),
  ("Build date", "29.11.2026"),
  ("Built with Python", f"v{platform.python_version()}"),
]

OS_NAMES = {"Windows": "Windows", "Darwin": "macOS", "Linux": "Linux"}
OS_NAME = OS_NAMES.get(platform.system(), platform.system())

class AboutFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(1, weight=1)

    CTk.CTkLabel(self, text="About", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    self.values = {}
    for row, (name, value) in enumerate(ROWS, start=1):
      CTk.CTkLabel(self, text=name, text_color=TEXT, font=("Arial", 14)) \
        .grid(row=row, column=0, padx=20, pady=6, sticky="w")
      val = CTk.CTkLabel(self, text=value, text_color=TEXT, font=("Arial", 14, "bold"), anchor="e")
      val.grid(row=row, column=1, padx=20, pady=6, sticky="e")
      self.values[name] = val

    CTk.CTkLabel(self, text="Python · CustomTkinter · psutil", text_color=TEXT, font=("Arial", 14)) \
      .grid(row=len(ROWS) + 1, column=0, padx=20, pady=(6, 10), sticky="w")
    CTk.CTkLabel(self, text=OS_NAME, text_color=DEFAULT_TEXT, font=("Arial", 14)) \
      .grid(row=len(ROWS) + 1, column=1, padx=20, pady=(6, 20), sticky="e")