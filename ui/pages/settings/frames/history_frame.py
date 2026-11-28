import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow, CURSOR

class HistoryFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="History", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Record metrics every")
    self.interval = SegmentedChoice(self, ["5 s", "10 s", "30 s"], "10 s")
    SettingRow.place(self.interval, 1)

    SettingRow.label(self, 2, "Keep data for")
    self.keep = SegmentedChoice(self, ["7 days", "30 days", "90 days"], "30 days")
    SettingRow.place(self.keep, 2)

    self.size_label = CTk.CTkLabel(self, text="Takes 4.2 MB", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.size_label.grid(row=3, column=0, padx=(20, 10), pady=(10, 20), sticky="w")

    self.clear_btn = CTk.CTkButton(self, text="Clear history", width=200, height=44, corner_radius=8, font=("Arial", 14, "bold"), text_color="white", fg_color="#d9534f", hover_color="#c9302c", cursor=CURSOR)
    self.clear_btn.grid(row=3, column=1, padx=(10, 20), pady=(10, 20), sticky="e")