import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors import units

class SentFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Sent", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_sent = CTk.CTkLabel(self, text=units.fmt_speed(0), font=("Arial", 30, "bold"))
    self.label_sent.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
  
  def set_value(self, mb_per_sec):
    self._last = mb_per_sec
    self.label_sent.configure(text=units.fmt_speed(mb_per_sec))

  def redraw(self):
    self.set_value(getattr(self, "_last", 0.0))