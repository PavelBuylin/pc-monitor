import re
import customtkinter as CTk
from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

ROWS = ["Model", "VRAM", "VRAM free", "Driver", "Core clock", "Memory clock", "Fan"]

class SpecsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(1, weight=1)

    label = CTk.CTkLabel(self, text="Specifications", text_color=DEFAULT_TEXT, font=("", 12))
    label.grid(row=0, column=0, columnspan=2, padx=10, pady=(10, 5), sticky="w")

    self.values = {}
    for row, name in enumerate(ROWS, start=1):
      CTk.CTkLabel(self, text=name, text_color=DEFAULT_TEXT, font=("", 12)) \
        .grid(row=row, column=0, padx=(10, 5), pady=3, sticky="w")
      
      val = CTk.CTkLabel(self, text="—", text_color=TEXT, font=("", 12, "bold"), anchor="e")
      val.grid(row=row, column=1, padx=(5, 10), pady=3, sticky="ew")
      self.values[name] = val

  def set_value(self, gpu):
    model = gpu["name"].replace("NVIDIA GeForce ", "").replace("NVIDIA ", "")
    model = re.sub(r"\s+\d+\s?GB$", "", model, flags=re.IGNORECASE)
    
    self.values["Model"].configure(text=model)
    self.values["VRAM"].configure(text=f"{round(gpu['memory_total'] / 1024)} GB")
    self.values["VRAM free"].configure(text=f"{gpu['memory_free'] / 1024:.1f} GB")
    self.values["Driver"].configure(text=gpu["driver"])
  
  def set_extra(self, extra):
    core = extra["core_clock"]
    mem = extra["memory_clock"]
    fan = extra["fan"]
    self.values["Core clock"].configure(text=f"{core} MHz" if core is not None else "—")
    self.values["Memory clock"].configure(text=f"{mem} MHz" if mem is not None else "—")
    self.values["Fan"].configure(text=f"{fan}%" if fan is not None else "—")
