import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class ActiveConnectionsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=400)
    
    self.grid_columnconfigure(0, weight=1)
    self.grid_rowconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Active connections", text_color=DEFAULT_TEXT, font=("", 14,))
    label.grid(row=0, column=0, pady=5, padx=5, sticky="w")