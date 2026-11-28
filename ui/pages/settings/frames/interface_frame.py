import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow, Switch

class InterfaceFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="Interface", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Theme")
    self.theme = SegmentedChoice(self, ["Dark", "Light"], "Dark")
    SettingRow.place(self.theme, 1)

    SettingRow.label(self, 2, "Minimize to tray on close")
    self.tray = Switch(self)
    self.tray.select()
    SettingRow.place(self.tray, 2)