import customtkinter as CTk
import platform

from ui.colors import FRAME_BG, TEXT, ACTIVE, HOVERING

CURSOR = "pointinghand" if platform.system() == "Darwin" else "hand2"

class ToolbarFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")

    self.grid_columnconfigure(6, weight=1)

    self.period_buttons = {}
    for col, name in enumerate(("Hour", "Day", "Week")):
      btn = CTk.CTkButton(self, text=name, width=90, height=40, corner_radius=10, font=("Arial", 14), text_color=TEXT, fg_color=FRAME_BG, hover_color=HOVERING, cursor=CURSOR, command=lambda n=name: self.select_period(n))
      btn.grid(row=0, column=col, padx=(0, 10))
      self.period_buttons[name] = btn
    self.select_period("Day")

    for col, (name, checked) in enumerate((("CPU", True), ("RAM", True), ("Disk", False)), start=3):
      box = CTk.CTkCheckBox(self, text=name, text_color=TEXT, font=("Arial", 14), cursor=CURSOR, width=0)
      if checked:
        box.select()
      box.grid(row=0, column=col, padx=(15, 5))

    self.csv_btn = CTk.CTkButton(self, text="Export CSV", width=120, height=40, corner_radius=10, font=("Arial", 14), text_color=TEXT, fg_color=FRAME_BG, hover_color=HOVERING, cursor=CURSOR)
    self.csv_btn.grid(row=0, column=7, padx=(0, 10))

    self.pdf_btn = CTk.CTkButton(self, text="Export PDF", width=120, height=40, corner_radius=10, font=("Arial", 14, "bold"), text_color="white", fg_color=ACTIVE, hover_color=ACTIVE, cursor=CURSOR)
    self.pdf_btn.grid(row=0, column=8)

  def select_period(self, name):
    for n, btn in self.period_buttons.items():
      if n == name:
        btn.configure(fg_color=ACTIVE, hover_color=ACTIVE, text_color="white", font=("Arial", 14, "bold"))
      else:
        btn.configure(fg_color=FRAME_BG, hover_color=HOVERING, text_color=TEXT, font=("Arial", 14))