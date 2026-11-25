import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT, GRID

STATS = [
  ("CPU", "3%", "94%", "31%"),
  ("RAM", "38%", "82%", "58%"),
  ("Disk C:", "72%", "73%", "73%"),
]

class StatsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=2)
    for col in (1, 2, 3):
      self.grid_columnconfigure(col, weight=1)

    CTk.CTkLabel(self, text="Statistics for the period", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=4, padx=15, pady=(12, 5), sticky="w")

    for col, name in enumerate(("Min", "Max", "Avg"), start=1):
      CTk.CTkLabel(self, text=name, text_color=DEFAULT_TEXT, font=("", 12)) \
        .grid(row=1, column=col, padx=5, pady=(0, 5), sticky="w")

    row = 2
    for name, low, high, avg in STATS:
      CTk.CTkFrame(self, height=1, fg_color=GRID).grid(row=row, column=0, columnspan=4, padx=15, sticky="ew")
      row += 1
      CTk.CTkLabel(self, text=name, text_color=TEXT, font=("", 13)) \
        .grid(row=row, column=0, padx=15, pady=8, sticky="w")
      for col, value in enumerate((low, high, avg), start=1):
        CTk.CTkLabel(self, text=value, text_color=TEXT, font=("", 13, "bold")) \
          .grid(row=row, column=col, padx=5, pady=8, sticky="w")
      row += 1

    CTk.CTkLabel(self, text="Peak load", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=row, column=0, columnspan=4, padx=15, pady=(15, 2), sticky="w")
    CTk.CTkLabel(self, text="14:32 · CPU 94%", text_color=TEXT, font=("", 13)) \
      .grid(row=row + 1, column=0, columnspan=4, padx=15, pady=(0, 10), sticky="w")