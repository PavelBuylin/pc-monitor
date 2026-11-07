import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class TopProcesses(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=120)
    
    self.grid_rowconfigure(2, weight=1)
    
    
  
  def update_usage(self):
    self.after(1000, self.update_usage)