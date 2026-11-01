import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class FilterEntry(CTk.CTkEntry):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, placeholder_text="Find by name or PID", width=500, height=55, font=("Arial", 14), text_color=DEFAULT_TEXT, border_width=0)