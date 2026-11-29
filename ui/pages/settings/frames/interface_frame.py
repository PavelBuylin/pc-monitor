import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow
from ui.tray import HAS_TRAY

from collectors import settings_store

class InterfaceFrame(CTk.CTkFrame):
  def __init__(self, master, on_theme=None, on_tray=None):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.on_theme = on_theme or (lambda mode: None)
    self.on_tray = on_tray or (lambda enabled: None)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="Interface", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Theme")
    self.theme = SegmentedChoice(self, ["Dark", "Light"], settings_store.get("theme"), command=self.on_theme)
    SettingRow.place(self.theme, 1)

    SettingRow.label(self, 2, "Minimize to tray on close")
    self.tray = CTk.CTkSwitch(self, text="", width=50, height=26, switch_width=48, switch_height=24, button_length=1, command=self.apply_tray)
    if settings_store.get("tray") and HAS_TRAY:
      self.tray.select()
    if not HAS_TRAY:
      self.tray.configure(state="disabled")
    SettingRow.place(self.tray, 2)

  def apply_tray(self):
    enabled = self.tray.get() == 1
    settings_store.set("tray", enabled)
    self.on_tray(enabled)

  def reset(self):
    self.theme.select(settings_store.get("theme"))
    self.tray.deselect()