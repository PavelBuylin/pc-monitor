import customtkinter as CTk

from ui.colors import TEXT, ACTIVE

class UpdateButton(CTk.CTkButton):
  def __init__(self, master):
    super().__init__(master, fg_color="#1c6094", corner_radius=10, height=55, font=("Arial", 14, "bold"), text_color=TEXT, text="Update", hover_color=ACTIVE, cursor="hand2")
    
    self.grid_columnconfigure(2, weight=1)