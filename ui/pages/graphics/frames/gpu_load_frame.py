import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.update_bar import update_bar

class GPULoadFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)
    
    label = CTk.CTkLabel(self, text="GPU load", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")

    self.label_percent = CTk.CTkLabel(self, text="0%", font=("Arial", 30, "bold"), width=110, anchor="w")
    self.label_percent.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")

    self.bar = CTk.CTkProgressBar(self, height=10, fg_color=("#d9d9d9", "#3d3d3d"))
    self.bar.set(0)
    self.bar.grid(row=2, column=0, padx=10, pady=(0, 10), sticky="ew")
    
    self.gpu_name = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 11))
    self.gpu_name.grid(row=3, column=0, padx=10, pady=2, sticky="w")

  def set_value(self, percent, gpu_name):
    self.label_percent.configure(text=f"{percent:.0f}%")
    update_bar(self.bar, percent)
    self.gpu_name.configure(text=gpu_name)