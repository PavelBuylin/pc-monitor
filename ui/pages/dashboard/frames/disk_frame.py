import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

class DiskFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=600)
    
    font=("", 14)
    font_val = ("", 14, "bold")
    
    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="Disk", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")
    
    # received
    self.label_recv = CTk.CTkLabel(self, text="Received", text_color=TEXT, font=font)
    self.label_recv.grid(row=1, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_recv_val = CTk.CTkLabel(self, text="1", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_recv_val.grid(row=1, column=1, padx=10, pady=(10, 3), sticky="e")
    
    # sent
    self.label_sent = CTk.CTkLabel(self, text="Sent", text_color=TEXT, font=font)
    self.label_sent.grid(row=2, column=0, padx=10, pady=(10, 3), sticky="w")
    
    self.label_sent_val = CTk.CTkLabel(self, text="1", text_color=TEXT, font=font_val, width=150, anchor="e")
    self.label_sent_val.grid(row=2, column=1, padx=10, pady=(10, 3), sticky="e")
    
    
  
  def update_usage(self):
    self.after(1000, self.update_usage)