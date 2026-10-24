import customtkinter as CTk

from ui.window_settings import WindowSettings
from ui.sidebar_frame import SidebarFrame

class App(CTk.CTk):
  def __init__(self):
    super().__init__(fg_color="#1a1a1a")
    
    WindowSettings(self)
    
    self.sidebar = SidebarFrame(self)
    self.sidebar.grid(row=0, column=0, sticky="ns")
    
    self.grid_rowconfigure(0, weight=1)