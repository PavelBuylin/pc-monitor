import customtkinter as CTk
import platform

from ui.sidebar_button import SidebarButton
from ui.colors import SIDEBAR_BG, TEXT, ACTIVE, HOVERING

class SidebarFrame(CTk.CTkFrame):
  def __init__(self, master, show_page, on_theme_change):
    super().__init__(master, width=240, fg_color=SIDEBAR_BG, corner_radius=0)
    self.on_theme_change = on_theme_change
    self.show_page_callback = show_page
    self.grid_propagate(False)

    self.title_label = CTk.CTkLabel(master=self, text="PC Monitor", text_color=TEXT, font=("Arial", 24, "bold"))
    self.title_label.grid(row=0, column=0, padx=30, pady=30, sticky="w")

    pages = ["Dashboard"]
    if platform.system() != "Darwin":
      pages.append("Graphics")
    pages += ["Processes", "Network", "History", "Settings"]

    self.buttons = {}
    for index, name in enumerate(pages, start=1):
      btn = SidebarButton(self, text=name, command=lambda n=name: self.select_page(n))
      btn.grid(row=index, column=0, padx=30, pady=(0, 10), sticky="ew")
      self.buttons[name] = btn

    spacer_row = len(pages) + 1
    self.grid_rowconfigure(spacer_row, weight=1)

    self.appearance_mode_option_menu = CTk.CTkOptionMenu(
      master=self, values=["Dark", "Light"], command=self.change_appearance_mode_event,
      text_color=TEXT, button_color=SIDEBAR_BG, button_hover_color=SIDEBAR_BG, fg_color=SIDEBAR_BG
    )
    self.appearance_mode_option_menu.grid(row=spacer_row + 1, column=0, pady=(0, 30))
    self.appearance_mode_option_menu.set("Theme: Dark")

  def change_appearance_mode_event(self, new_appearance_mode):
    CTk.set_appearance_mode(new_appearance_mode)
    self.appearance_mode_option_menu.set(f"Theme: {new_appearance_mode}")
    self.on_theme_change()

  def select_page(self, page_name):
    for name, btn in self.buttons.items():
      if name == page_name:
        btn.configure(fg_color=ACTIVE, hover_color=ACTIVE)
      else:
        btn.configure(fg_color="transparent", hover_color=HOVERING)

    self.show_page_callback(page_name)