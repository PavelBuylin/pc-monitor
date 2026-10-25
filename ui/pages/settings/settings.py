import customtkinter as CTk

from ui.colors import TEXT

class SettingsPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    lbl1 = CTk.CTkLabel(self, text="SettingsPage", text_color=TEXT, font=("Arial", 18, "bold"))
    lbl1.pack(pady=50)