import customtkinter as CTk

from ui.colors import FRAME_BG
from collectors.cpu import get_cpu_name

class ProcessorFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG)
    
    self.grid_columnconfigure(1, weight=1)
    
    label = CTk.CTkLabel(self, text="CPU")
    label.grid(row=0, column=0, padx=10, pady=10, sticky="w")
    
    cpu_name = CTk.CTkLabel(self, text=get_cpu_name(), font=("Arial", 11))
    cpu_name.grid(row=1, column=0, padx=10, pady=10, sticky="w")