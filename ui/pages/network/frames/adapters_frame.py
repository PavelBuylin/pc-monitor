import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class AdaptersFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Adapters", text_color=DEFAULT_TEXT, font=("", 14,))
    label.grid(pady=5, padx=5, sticky="w")