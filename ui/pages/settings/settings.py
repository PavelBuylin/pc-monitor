import customtkinter as CTk

from ui.colors import TEXT

class SettingsPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    self.grid_columnconfigure(1, weight=1)
    
    lbl1 = CTk.CTkLabel(self, text="SettingsPage", text_color=TEXT, font=("Arial", 24, "bold"))
    lbl1.pack(pady=30, anchor="nw")