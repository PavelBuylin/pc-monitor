import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow

from collectors import settings_store, autostart

class GeneralFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="General", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Data refresh")
    self.refresh = SegmentedChoice(self, ["1 s", "2 s", "5 s"], f"{settings_store.get('refresh')} s", command=self.on_refresh)
    SettingRow.place(self.refresh, 1)

    SettingRow.label(self, 2, "Start with system")
    self.autostart = CTk.CTkSwitch(self, text="", width=50, height=26, switch_width=48, switch_height=24, button_length=1, command=self.on_autostart)
    if autostart.is_enabled():
      self.autostart.select()
    SettingRow.place(self.autostart, 2)

  def on_refresh(self, option):
    settings_store.set("refresh", int(option.split()[0]))

  def on_autostart(self):
    wanted = self.autostart.get() == 1
    try:
      autostart.set_enabled(wanted)
    except Exception:
      self.autostart.deselect() if wanted else self.autostart.select()

  def reset(self):
    self.refresh.select(f"{settings_store.get('refresh')} s")
    autostart.set_enabled(False)
    self.autostart.deselect()