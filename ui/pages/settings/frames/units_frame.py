import customtkinter as CTk
import platform

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow

from collectors import settings_store, units

class UnitsFrame(CTk.CTkFrame):
  def __init__(self, master, on_change=None):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    self.on_change = on_change or (lambda: None)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="Units", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    if platform.system() != "Darwin":
      SettingRow.label(self, 1, "Temperature")

      self.on_change = on_change or (lambda: None)
      self.temperature = SegmentedChoice(self, list(units.TEMP_UNITS), units.temp_unit(), command=lambda o: self.apply("temp_unit", o))

      SettingRow.place(self.temperature, 1)

    SettingRow.label(self, 2, "Network speed")
    self.speed = SegmentedChoice(self, list(units.SPEED_UNITS), units.speed_unit(), command=lambda o: self.apply("speed_unit", o))

    SettingRow.place(self.speed, 2)

  def apply(self, key, value):
    settings_store.set(key, value)
    self.on_change()