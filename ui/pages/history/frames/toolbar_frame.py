import customtkinter as CTk
import platform

from ui.colors import FRAME_BG, TEXT, ACTIVE, HOVERING

CURSOR = "pointinghand" if platform.system() == "Darwin" else "hand2"

class ToolbarFrame(CTk.CTkFrame):
  def __init__(self, master, on_period, on_metric, on_pdf):
    super().__init__(master, fg_color="transparent")

    self.on_period = on_period
    self.on_metric = on_metric
    self.grid_columnconfigure(6, weight=0)
    self.grid_columnconfigure(7, weight=1)
    self.grid_columnconfigure(8, weight=1)

    self.period_buttons = {}
    for col, (name, key) in enumerate((("Hour", "hour"), ("Day", "day"), ("Week", "week"))):
      btn = CTk.CTkButton(self, text=name, width=90, height=40, corner_radius=10, font=("Arial", 14), text_color=TEXT, fg_color=FRAME_BG, hover_color=HOVERING, cursor=CURSOR, command=lambda k=key: self.choose_period(k))
      btn.grid(row=0, column=col, padx=(0, 10))
      self.period_buttons[key] = btn
    self.highlight("day")

    self.boxes = {}
    for col, (key, name, checked) in enumerate((("cpu", "CPU", True), ("ram", "RAM", True), ("disk", "Disk", False)), start=3):
      box = CTk.CTkCheckBox(self, width=0, text=name, text_color=TEXT, font=("Arial", 14), cursor=CURSOR,command=lambda k=key: self.on_metric(k, self.boxes[k].get() == 1))
      if checked:
        box.select()
      box.grid(row=0, column=col, padx=(15, 5))
      self.boxes[key] = box

    CTk.CTkButton(self, text="Export PDF", width=240, height=40, corner_radius=10, font=("Arial", 14, "bold"), text_color="white", fg_color=ACTIVE, hover_color=ACTIVE, cursor=CURSOR, command=on_pdf) \
      .grid(row=0, column=7, columnspan=2, sticky="ew", padx=(10, 0))

  def choose_period(self, key):
    self.highlight(key)
    self.on_period(key)

  def highlight(self, key):
    for k, btn in self.period_buttons.items():
      if k == key:
        btn.configure(fg_color=ACTIVE, hover_color=ACTIVE, text_color="white", font=("Arial", 14, "bold"))
      else:
        btn.configure(fg_color=FRAME_BG, hover_color=HOVERING, text_color=TEXT, font=("Arial", 14))