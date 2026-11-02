import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, SIDEBAR_BG

class SortOptionMenu(CTk.CTkOptionMenu):
  def __init__(self, master):
    super().__init__(master, fg_color=SIDEBAR_BG, corner_radius=10, height=55, font=("Arial", 14), text_color=DEFAULT_TEXT, button_color=SIDEBAR_BG, button_hover_color=SIDEBAR_BG, values=["CPU", "RAM"], command=self.change_sort_option_menu_event)
    
    self.processes = []
    
    self._canvas.itemconfig("dropdown_arrow", text="⏷", font=("Arial", 14), fill="#a3a3a3")
    
    self.set("Sort: CPU")
  
  def set_processes_data(self, data):
    self.processes = data
  
  def change_sort_option_menu_event(self, new_sort_option):
    self.set(f"Sort: {new_sort_option}")
    
    print(self.processes)