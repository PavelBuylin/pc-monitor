import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT, GRID

HEADERS = ("Time", "CPU", "RAM", "Disk")
RECORDS = [
  ("24.11 15:42:10", "42%", "61%", "73%"),
  ("24.11 15:42:00", "38%", "61%", "73%"),
  ("24.11 15:41:50", "45%", "60%", "73%"),
  ("24.11 15:41:40", "31%", "60%", "73%"),
]

class RecordsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    for col in range(4):
      self.grid_columnconfigure(col, weight=1, uniform="records")

    CTk.CTkLabel(self, text="Records", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=4, padx=15, pady=(12, 2), sticky="w")

    for col, name in enumerate(HEADERS):
      CTk.CTkLabel(self, text=name, text_color=DEFAULT_TEXT, font=("", 12)) \
        .grid(row=1, column=col, padx=15, pady=(0, 4), sticky="w")

    row = 2
    for record in RECORDS:
      CTk.CTkFrame(self, height=1, fg_color=GRID).grid(row=row, column=0, columnspan=4, padx=15, sticky="ew")
      row += 1
      for col, value in enumerate(record):
        CTk.CTkLabel(self, text=value, text_color=TEXT, font=("", 13)) \
          .grid(row=row, column=col, padx=15, pady=8, sticky="w")
      row += 1