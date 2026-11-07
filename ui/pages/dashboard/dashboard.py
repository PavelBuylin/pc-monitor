import customtkinter as CTk

from ui.colors import TEXT, DEFAULT_TEXT
from collectors.get_os import get_os

from ui.pages.dashboard.frames.cpu_frame import ProcessorFrame
from ui.pages.dashboard.frames.ram_frame import RAMFrame
from ui.pages.dashboard.frames.storage_frame import StorageFrame
from ui.pages.dashboard.frames.graph_frame import GraphFrame
from ui.pages.dashboard.frames.network_gpu_frame import NetworkGPUFrame
from ui.pages.dashboard.frames.disk_frame import DiskFrame
from ui.pages.dashboard.frames.top_processes import TopProcesses

class DashboardPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    self.grid_columnconfigure(1, weight=1)
    self.grid_rowconfigure(2, weight=1)
    
    page_name = CTk.CTkLabel(self, text="Dashboard", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")
    
    os_name = CTk.CTkLabel(self, text=get_os(),text_color=DEFAULT_TEXT, font=("Arial", 14))
    os_name.grid(row=0, column=1, columnspan=3, pady=30, sticky="e")
    
    cpu_frame = ProcessorFrame(self)
    cpu_frame.grid(row=1, column=0, sticky="ew", padx=5)
    
    ram_frame = RAMFrame(self)
    ram_frame.grid(row=1, column=1, sticky="ew", padx=5)
    
    storage_frame = StorageFrame(self)
    storage_frame.grid(row=1, column=2, sticky="ew", padx=5)
    
    for i in range(3):
      self.grid_columnconfigure(i, weight=1, uniform="cards")
      
    self.graph_frame = GraphFrame(self)
    self.graph_frame.grid(row=2, column=0, sticky="nsew", columnspan=2, rowspan=3, padx=5, pady=(10, 20))
    
    network_gpu_frame = NetworkGPUFrame(self)
    network_gpu_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=(10, 5))

    disk_frame = DiskFrame(self)
    disk_frame.grid(row=3, column=2, sticky="nsew", padx=5, pady=(5, 5))

    top_processes = TopProcesses(self)
    top_processes.grid(row=4, column=2, sticky="nsew", padx=5, pady=(5, 20))
  
  def update_colors(self):
    self.graph_frame.update_color()