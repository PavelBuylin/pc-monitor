import customtkinter as CTk
import platform

from ui.colors import TEXT, ACTIVE, HOVERING, GRID

CURSOR = "pointinghand" if platform.system() == "Darwin" else "hand2"

class SegmentedChoice(CTk.CTkFrame):
  def __init__(self, master, options, selected, command=None):
    super().__init__(master, fg_color="transparent")

    self.command = command
    self.buttons = {}
    for col, option in enumerate(options):
      btn = CTk.CTkButton(self, text=option, height=36, width=0, corner_radius=8, border_width=1, border_color=GRID, font=("Arial", 13), cursor=CURSOR, command=lambda o=option: self.choose(o))
      btn.grid(row=0, column=col, padx=(0 if col == 0 else 6, 0), ipadx=6)
      self.buttons[option] = btn
    self.select(selected)

  def choose(self, option):
    self.select(option)
    if self.command:
      self.command(option)

  def select(self, option):
    self.value = option
    for name, btn in self.buttons.items():
      if name == option:
        btn.configure(fg_color=ACTIVE, hover_color=ACTIVE, text_color="white", font=("Arial", 13, "bold"))
      else:
        btn.configure(fg_color="transparent", hover_color=HOVERING, text_color=TEXT, font=("Arial", 13))


class SettingRow:
  @staticmethod
  def label(frame, row, text):
    lbl = CTk.CTkLabel(frame, text=text, text_color=TEXT, font=("Arial", 14), anchor="w")
    lbl.grid(row=row, column=0, padx=(20, 10), pady=10, sticky="w")
    return lbl

  @staticmethod
  def place(widget, row):
    widget.grid(row=row, column=1, padx=(10, 20), pady=10, sticky="e")

class Switch(CTk.CTkSwitch):
  def __init__(self, master, value=True):
    super().__init__(master, text="", width=50, height=26, switch_width=48, switch_height=24, button_length=1, cursor=CURSOR)
    if value:
      self.select()