import customtkinter as CTk
import platform

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

from collectors.network import get_network_speed
from collectors.gpu import get_gpu_info
from collectors import settings_store, units

class NetworkGPUFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    self.sys_name = platform.system()
    
    font=("", 14)
    font_val = ("", 14, "bold")
    
    self.columnconfigure(1, weight=1)
    
    label = CTk.CTkLabel(self, text=f"{"Network and GPU" if self.sys_name != "Darwin" else "Network"}", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    # received
    self.label_recv = CTk.CTkLabel(self, text="Received", text_color=TEXT, font=font)
    self.label_recv.grid(row=1, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_recv_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_recv_val.grid(row=1, column=1, padx=10, pady=(10, 3), sticky="e")
    
    # sent
    self.label_sent = CTk.CTkLabel(self, text="Sent", text_color=TEXT, font=font)
    self.label_sent.grid(row=2, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_sent_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_sent_val.grid(row=2, column=1, padx=10, pady=(10, 3), sticky="e")

    if self.sys_name != "Darwin":
      # gpu
      self.label_gpu = CTk.CTkLabel(self, text="GPU", text_color=TEXT, font=font)
      self.label_gpu.grid(row=3, column=0, padx=10, pady=(10, 3), sticky="w")
      
      self.label_gpu_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
      self.label_gpu_val.grid(row=3, column=1, padx=10, pady=(10, 3), sticky="e")
      
      # temperature
      self.label_temp = CTk.CTkLabel(self, text="Temperature of GPU", text_color=TEXT, font=font)
      self.label_temp.grid(row=4, column=0, padx=10, pady=(10, 3), sticky="w")
      
      self.label_temp_val = CTk.CTkLabel(self, text="", text_color=TEXT, font=font_val, width=150, anchor="e")
      self.label_temp_val.grid(row=4, column=1, padx=10, pady=(10, 3), sticky="e")
    
    self.update_info()
  
  def update_info(self):
    network = get_network_speed()
    gpu = get_gpu_info()

    self._network = network
    self._gpu = gpu
    
    self.label_recv_val.configure(text=units.fmt_speed(network["recv"]))
    self.label_sent_val.configure(text=units.fmt_speed(network["sent"]))
    
    if self.sys_name != "Darwin" and gpu:
      self.label_gpu_val.configure(text=f"{gpu['load']:.0f}%")
      self.label_temp_val.configure(text=units.fmt_temp(gpu["temperature"]))
    
    self.after(settings_store.interval_ms(), self.update_info)

  def redraw(self):
    network = getattr(self, "_network", None)
    gpu = getattr(self, "_gpu", None)
    if network:
      self.label_recv_val.configure(text=units.fmt_speed(network["recv"]))
      self.label_sent_val.configure(text=units.fmt_speed(network["sent"]))
    if gpu and self.sys_name != "Darwin":
      self.label_temp_val.configure(text=units.fmt_temp(gpu["temperature"]))