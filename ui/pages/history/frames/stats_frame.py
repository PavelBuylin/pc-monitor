import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT, GRID
from collectors.history_db import METRICS, NAMES, format_time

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

    self.cells = {}
    row = 2
    for key in METRICS:
      CTk.CTkFrame(self, height=1, fg_color=GRID).grid(row=row, column=0, columnspan=4, padx=15, sticky="ew")
      row += 1
      CTk.CTkLabel(self, text=NAMES[key], text_color=TEXT, font=("", 13)) \
        .grid(row=row, column=0, padx=15, pady=8, sticky="w")
      for i in range(3):
        label = CTk.CTkLabel(self, text="—", text_color=TEXT, font=("", 13, "bold"))
        label.grid(row=row, column=i + 1, padx=5, pady=8, sticky="w")
        self.cells[(key, i)] = label
      row += 1

    CTk.CTkLabel(self, text="Peak load", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=row, column=0, columnspan=4, padx=15, pady=(15, 2), sticky="w")
    self.peak = CTk.CTkLabel(self, text="—", text_color=TEXT, font=("", 13))
    self.peak.grid(row=row + 1, column=0, columnspan=4, padx=15, pady=(0, 10), sticky="w")

  def set_data(self, stats, peak):
    for key in METRICS:
      for i, value in enumerate(stats[key]):
        self.cells[(key, i)].configure(text="—" if value is None else f"{value:.0f}%")

    if peak and peak[1] is not None:
      self.peak.configure(text=f"{format_time(peak[0])} · CPU {peak[1]:.0f}%")
    else:
      self.peak.configure(text="—")