import customtkinter as CTk

from ui.window_settings import WindowSettings
from ui.sidebar_frame import SidebarFrame
from ui.page_container import PageContainer
from ui.pages.dashboard.dashboard import DashboardPage
from ui.pages.processes.processes import ProcessesPage
from ui.pages.settings.settings import SettingsPage
from ui.colors import BG

class App(CTk.CTk):
  def __init__(self):
    super().__init__(fg_color=BG)
    CTk.set_appearance_mode("Dark")
    
    WindowSettings(self)
    
    self.sidebar = SidebarFrame(self, self.show_page, self.update_theme)
    self.sidebar.grid(row=0, column=0, sticky="ns")
    
    self.page_container = PageContainer(self)
    
    self.page_dashboard = DashboardPage(self.page_container)
    self.page_container.frames["Dashboard"] = self.page_dashboard
    
    self.page_processes = ProcessesPage(self.page_container)
    self.page_container.frames["Processes"] = self.page_processes
    
    self.page_settings = SettingsPage(self.page_container)
    self.page_container.frames["Settings"] = self.page_settings
        
    self.grid_rowconfigure(0, weight=1)
    self.grid_columnconfigure(1, weight=1)
    
    self.sidebar.select_page("Processes")
  
  def show_page(self, page_name):
    frame = self.page_container.frames[page_name]
    frame.tkraise()
  
  def update_theme(self):
    self.page_dashboard.update_colors()
    self.page_processes.processes_frame.apply_theme()