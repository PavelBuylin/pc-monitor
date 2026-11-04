import customtkinter as CTk

from ui.colors import TEXT

class SidebarButton(CTk.CTkButton):
  def __init__(self, master, text, command):
    super().__init__(master, text=text, text_color=TEXT, font=("Arial", 14, "bold"), corner_radius=12, anchor="w", height=50, width=180, cursor="pointinghand", command=command)