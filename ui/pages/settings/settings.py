import customtkinter as CTk

from ui.colors import TEXT

from ui.pages.settings.frames.general_frame import GeneralFrame
from ui.pages.settings.frames.history_frame import HistoryFrame
from ui.pages.settings.frames.units_frame import UnitsFrame
from ui.pages.settings.frames.interface_frame import InterfaceFrame
from ui.pages.settings.frames.about_frame import AboutFrame
from ui.pages.settings.widgets import CURSOR
from ui.colors import FRAME_BG, HOVERING

class SettingsPage(CTk.CTkFrame):
  def __init__(self, master, on_units_change=None, on_theme_change=None, on_tray_change=None):
    super().__init__(master, fg_color="transparent")

    self.grid(row=0, column=0, sticky="nsew")

    for i in range(2):
      self.grid_columnconfigure(i, weight=1, uniform="cols")
    self.grid_rowconfigure(2, weight=1)

    CTk.CTkLabel(self, text="Settings", text_color=TEXT, font=("Arial", 24, "bold")) \
      .grid(row=0, column=0, pady=30, sticky="w")

    self.reset_btn = CTk.CTkButton(self, text="Reset to defaults", width=0, height=40, corner_radius=10, font=("Arial", 14), text_color=TEXT, fg_color=FRAME_BG, hover_color=HOVERING, cursor=CURSOR)
    self.reset_btn.grid(row=0, column=1, padx=5, pady=30, sticky="e", ipadx=10)

    left = CTk.CTkFrame(self, fg_color="transparent")
    left.grid(row=1, column=0, rowspan=2, sticky="nsew", padx=5)
    left.grid_columnconfigure(0, weight=1)
    left.grid_rowconfigure(1, weight=1)

    GeneralFrame(left).grid(row=0, column=0, sticky="ew", pady=(0, 10))
    HistoryFrame(left).grid(row=1, column=0, sticky="nsew", pady=(0, 20))

    right = CTk.CTkFrame(self, fg_color="transparent")
    right.grid(row=1, column=1, rowspan=2, sticky="nsew", padx=5)
    right.grid_columnconfigure(0, weight=1)
    right.grid_rowconfigure(2, weight=1)

    self.units_frame = UnitsFrame(right, on_change=on_units_change)
    self.units_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))

    self.interface_frame = InterfaceFrame(right, on_theme=on_theme_change, on_tray=on_tray_change)
    self.interface_frame.grid(row=1, column=0, sticky="ew", pady=(0, 10))

    AboutFrame(right).grid(row=2, column=0, sticky="nsew", pady=(0, 20))