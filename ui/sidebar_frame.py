import customtkinter as CTk

from ui.sidebar_button import SidebarButton
from ui.colors import SIDEBAR_BG, TEXT, ACTIVE, HOVERING

class SidebarFrame(CTk.CTkFrame):
  def __init__(self, master, show_page, on_theme_change):
    super().__init__(master, width=240, fg_color=SIDEBAR_BG, corner_radius=0)
    self.on_theme_change = on_theme_change
    self._deactivate_windows_window_header_manipulation = True
    self.grid_propagate(False)
    
    self.show_page_callback = show_page
        
    self.title_label = CTk.CTkLabel(master=self, text="PC Monitor", text_color=TEXT, font=("Arial", 24, "bold"))
    self.title_label.grid(row=0, column=0, padx=30, pady=30, sticky="w")
    
    self.dashboard_btn = SidebarButton(self, "Dashboard", command=lambda: self.select_page("Dashboard"))
    self.dashboard_btn.grid(row=1, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.processes_btn = SidebarButton(self, text="Processes", command=lambda: self.select_page("Processes"))
    self.processes_btn.grid(row=2, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.network_btn = SidebarButton(self, text="Network", command=lambda: self.select_page("Network"))
    self.network_btn.grid(row=3, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.settings_btn = SidebarButton(self, text="Settings", command=lambda: self.select_page("Settings"))
    self.settings_btn.grid(row=4, column=0, padx=30, pady=(0, 10), sticky="ew")
    
    self.appearance_mode_option_menu = CTk.CTkOptionMenu(master=self, values=["Dark", "Light"], command=self.change_appearance_mode_event, text_color=TEXT, button_color=SIDEBAR_BG, button_hover_color=SIDEBAR_BG, fg_color=SIDEBAR_BG)
    self.grid_rowconfigure(5, weight=1)
    self.appearance_mode_option_menu.grid(row=6, column=0, pady=(0, 30))
    self.appearance_mode_option_menu.set("Theme: Dark")
    
  def change_appearance_mode_event(self, new_appearance_mode):
    CTk.set_appearance_mode(new_appearance_mode)
    self.appearance_mode_option_menu.set(f"Theme: {new_appearance_mode}")
    self.on_theme_change()
    
  def select_page(self, page_name):
    buttons = {
      "Dashboard": self.dashboard_btn,
      "Processes": self.processes_btn,
      "Network": self.network_btn,
      "Settings": self.settings_btn
    }
    
    for name, btn in buttons.items():
      if (name == page_name):
        btn.configure(fg_color=ACTIVE, hover_color=ACTIVE)
      else:
        btn.configure(fg_color="transparent", hover_color=HOVERING)
    
    self.show_page_callback(page_name)