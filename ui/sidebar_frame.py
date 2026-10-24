import customtkinter as CTk

from ui.sidebar_button import SidebarButton

class SidebarFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, width=240, fg_color="#303030")
    self.grid_propagate(False)
        
    self.title_label = CTk.CTkLabel(master=self, text="PC Monitor", text_color="white", font=("Arial", 24, "bold"))
    self.title_label.grid(row=0, column=0, padx=30, pady=30, sticky="w")
    
    self.dashboard_btn = SidebarButton(self, "Dashboard", fg_color="#1f6aa5", active=True)
    self.dashboard_btn.grid(row=1, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.processes_btn = SidebarButton(self, text="Processes", fg_color="transparent")
    self.processes_btn.grid(row=2, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.settings_btn = SidebarButton(self, text="Settings", fg_color="transparent")
    self.settings_btn.grid(row=3, column=0, padx=30, pady=(0, 10), sticky="ew")