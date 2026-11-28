import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow, Switch

class GeneralFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="General", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Data refresh")
    self.refresh = SegmentedChoice(self, ["1 s", "2 s", "5 s"], "2 s")
    SettingRow.place(self.refresh, 1)

    SettingRow.label(self, 2, "Start with system")
    self.autostart = Switch(self)
    self.autostart.select()
    SettingRow.place(self.autostart, 2)