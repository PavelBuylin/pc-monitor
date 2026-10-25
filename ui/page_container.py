import customtkinter as CTk

from ui.colors import BG

class PageContainer(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=BG)
    
    self.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)
    
    self.grid_rowconfigure(0, weight=1)
    self.grid_columnconfigure(0, weight=1)
    
    self.frames = {}