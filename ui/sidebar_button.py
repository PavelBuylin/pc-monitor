import customtkinter as CTk

class SidebarButton(CTk.CTkButton):
  def __init__(self, master, text, fg_color, active=False):
    super().__init__(master, text=text, text_color="white", fg_color=fg_color, font=("Arial", 14, "bold"), corner_radius=12, anchor="w", height=40, width=180, cursor="hand2",  hover_color="#1f6aa5" if active else "#454545")