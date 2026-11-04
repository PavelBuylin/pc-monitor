import customtkinter as CTk

from ui.colors import TEXT, ACTIVE

class TerminateProcessButton(CTk.CTkButton):
  def __init__(self, master):
    super().__init__(master, fg_color="#e5484d", corner_radius=10, height=55, font=("Arial", 14, "bold"), text_color="white", text="Terminate process", hover_color="#d64348", cursor="pointinghand")
    
    self.grid_columnconfigure(2, weight=1)