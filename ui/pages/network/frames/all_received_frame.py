import customtkinter as CTk
import threading

from ui.colors import FRAME_BG, DEFAULT_TEXT

class AllReceivedFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Received per session", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_received = CTk.CTkLabel(self, text="0.0 B", font=("Arial", 30, "bold"))
    self.label_received.grid(row=1, column=0, padx=10, pady=(0, 10), sticky="w")
  
  def set_value(self, mb_per_sec):
    self.label_received.configure(text=mb_per_sec)