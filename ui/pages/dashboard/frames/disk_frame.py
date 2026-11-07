import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class DiskFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=100)
    
    self.grid_columnconfigure(0, weight=1)
    
    
  
  def update_usage(self):
    self.after(1000, self.update_usage)