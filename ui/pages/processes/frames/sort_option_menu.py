import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, SIDEBAR_BG

class SortOptionMenu(CTk.CTkOptionMenu):
  def __init__(self, master, on_change):
    super().__init__(master, fg_color=SIDEBAR_BG, corner_radius=10, height=55, font=("Arial", 14), text_color=DEFAULT_TEXT, button_color=SIDEBAR_BG, button_hover_color=SIDEBAR_BG, values=["CPU", "RAM"], command=self.change_sort_option_menu_event)

    self.on_change = on_change
    self._canvas.itemconfig("dropdown_arrow", fill="#a3a3a3")
    self.set("Sort: CPU")
  
  def change_sort_option_menu_event(self, new_sort_option):
    self.set(f"Sort: {new_sort_option}")
    self.on_change(new_sort_option)