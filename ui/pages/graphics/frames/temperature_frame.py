import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors import units

class TemperatureFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    label = CTk.CTkLabel(self, text="Temperature", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")

    self.label_value = CTk.CTkLabel(self, text="0 °C", font=("Arial", 30, "bold"))
    self.label_value.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")

  def set_value(self, temp):
    self._last = temp
    self.label_value.configure(text=units.fmt_temp(temp))

  def redraw(self):
    if hasattr(self, "_last"):
      self.set_value(self._last)