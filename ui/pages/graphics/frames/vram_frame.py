import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

from collectors.update_bar import update_bar

class VRAMFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    label = CTk.CTkLabel(self, text="VRAM", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")

    self.label_percent = CTk.CTkLabel(self, text="0%", font=("Arial", 30, "bold"), width=110, anchor="w")
    self.label_percent.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")

    self.bar = CTk.CTkProgressBar(self, height=10, fg_color=("#d9d9d9", "#3d3d3d"))
    self.bar.set(0)
    self.bar.grid(row=2, column=0, padx=10, pady=(0, 2), sticky="ew")

    self.info = CTk.CTkLabel(self, text="0 / 0 GB", text_color=DEFAULT_TEXT, font=("Arial", 11))
    self.info.grid(row=3, column=0, padx=10, pady=(2, 10), sticky="w")

  def set_value(self, used_mb, total_mb):
    percent = used_mb / total_mb * 100 if total_mb else 0
    self.label_percent.configure(text=f"{percent:.0f}%")
    update_bar(self.bar, percent)
    self.info.configure(text=f"{used_mb / 1024:.1f} / {total_mb / 1024:.0f} GB")