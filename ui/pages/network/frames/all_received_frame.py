import customtkinter as CTk
import threading

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.cpu import get_cpu_name, get_cpu_usage
from collectors.update_bar import update_bar

class AllReceivedFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Received per session", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_received = CTk.CTkLabel(self, text="1.2 GB", font=("Arial", 30, "bold"))
    self.label_received.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
    
  def start_thread(self):
    thread = threading.Thread(target=self.set_cpu_name)
    thread.daemon = True
    thread.start()
  
  def set_cpu_name(self):
    cpu_name = get_cpu_name()
    self.after(0, self.display_data, cpu_name)
  
  def display_data(self, data):
    self.cpu_name.configure(text=data)
  
  def update_usage(self):
    usage = get_cpu_usage()
    self.label_percent.configure(text=f"{usage:.0f}%")
    self.bar.set(usage / 100)
    update_bar(self.bar, usage)
    self.after(1000, self.update_usage)