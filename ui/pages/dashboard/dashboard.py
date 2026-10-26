import customtkinter as CTk

from ui.colors import TEXT, DEFAULT_TEXT
from collectors.windows import get_os
from ui.pages.dashboard.frames.cpu_frame import ProcessorFrame

class DashboardPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    self.grid_columnconfigure(1, weight=1)
    
    page_name = CTk.CTkLabel(self, text="Dashboard", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")
    
    os_name = CTk.CTkLabel(self, text=get_os(),text_color=DEFAULT_TEXT, font=("Arial", 14))
    os_name.grid(row=0, column=1, pady=30, sticky="e")
    
    processor_frame = ProcessorFrame(self)
    processor_frame.grid_columnconfigure(1, weight=1)
    processor_frame.grid(row=1, column=0)