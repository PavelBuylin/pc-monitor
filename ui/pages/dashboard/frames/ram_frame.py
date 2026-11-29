import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.update_bar import update_bar
from collectors.memory import get_ram_info
from collectors import settings_store

class RAMFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="RAM", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_percent = CTk.CTkLabel(self, text="0%", font=("Arial", 30, "bold"), width=110, anchor="w")
    self.label_percent.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")
    
    self.bar = CTk.CTkProgressBar(self, height=10, fg_color=("#d9d9d9", "#3d3d3d"))
    self.bar.grid(row=2, column=0, padx=10, pady=(0, 2), sticky="ew")
    
    self.ram_info = CTk.CTkLabel(self, text="0", text_color=DEFAULT_TEXT, font=("Arial", 11))
    self.ram_info.grid(row=3, column=0, padx=10, pady=2, sticky="w")
    
    self.update_usage()
  
  def update_usage(self):
    ram_info = get_ram_info()
    self.label_percent.configure(text=f"{ram_info["percent"]:.0f}%")
    self.bar.set(ram_info["percent"] / 100)
    self.ram_info.configure(text=f"{ram_info["used"]} / {ram_info["total"]} GB")
    update_bar(self.bar, ram_info["percent"])
    self.after(settings_store.interval_ms(), self.update_usage)