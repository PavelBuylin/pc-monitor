import customtkinter as CTk
import threading

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.cpu import get_cpu_name, get_cpu_usage
from collectors.update_bar import update_bar
from collectors import settings_store

class ProcessorFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="CPU", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_percent = CTk.CTkLabel(self, text="0%", font=("Arial", 30, "bold"), width=110, anchor="w")
    self.label_percent.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")
    
    self.bar = CTk.CTkProgressBar(self, height=10, fg_color=("#d9d9d9", "#3d3d3d"))
    self.bar.grid(row=2, column=0, padx=10, pady=(0, 2), sticky="ew")
    
    self.cpu_name = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 11))
    self.cpu_name.grid(row=3, column=0, padx=10, pady=2, sticky="w")
    
    self.start_thread()
    self.update_usage()
    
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
    self.after(settings_store.interval_ms(), self.update_usage)