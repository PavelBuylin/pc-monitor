import customtkinter as CTk
from collectors.disk import get_disk_speed
from collectors import settings_store

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

class DiskFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=600)
    
    font=("", 14)
    font_val = ("", 14, "bold")
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Disk", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    # read
    self.label_read = CTk.CTkLabel(self, text="Read", text_color=TEXT, font=font)
    self.label_read.grid(row=1, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_read_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_read_val.grid(row=1, column=1, padx=10, pady=(10, 3), sticky="e")
    
    # write
    self.label_write = CTk.CTkLabel(self, text="Write", text_color=TEXT, font=font)
    self.label_write.grid(row=2, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_write_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_write_val.grid(row=2, column=1, padx=10, pady=(10, 3), sticky="e")

    self.update_info()
  
  def update_info(self):
    disk = get_disk_speed()
    
    self.label_read_val.configure(text=f"{disk["read"]:.1f} MB/s")
    self.label_write_val.configure(text=f"{disk["write"]:.1f} MB/s")
    
    self.after(settings_store.interval_ms(), self.update_info)