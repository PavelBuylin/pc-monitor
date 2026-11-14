import customtkinter as CTk
import threading

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.cpu import get_cpu_name, get_cpu_usage
from collectors.update_bar import update_bar

class SentFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Sent", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_sent = CTk.CTkLabel(self, text="0.0 MB/s", font=("Arial", 30, "bold"))
    self.label_sent.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
  
  def set_value(self, mb_per_sec):
    self.label_sent.configure(text=f"{mb_per_sec:.1f} MB/s")