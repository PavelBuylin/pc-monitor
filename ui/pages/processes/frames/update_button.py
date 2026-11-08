import customtkinter as CTk
import platform

from ui.colors import TEXT, ACTIVE

class UpdateButton(CTk.CTkButton):
  def __init__(self, master, update_processes):
    super().__init__(master, fg_color="#216fab", corner_radius=10, height=55, font=("Arial", 14, "bold"), text_color="white", text="Update", hover_color=ACTIVE, cursor=f"{"hand2" if platform.system() != "Darwin" else "pointinghand"}", command=update_processes)
    
    self.grid_columnconfigure(2, weight=1)