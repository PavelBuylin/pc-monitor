import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow

class UnitsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="Units", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Temperature")
    self.temperature = SegmentedChoice(self, ["°C", "°F"], "°C")
    SettingRow.place(self.temperature, 1)

    SettingRow.label(self, 2, "Network speed")
    self.speed = SegmentedChoice(self, ["MB/s", "Mbit/s"], "MB/s")
    SettingRow.place(self.speed, 2)