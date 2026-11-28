import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, TEXT

from ui.pages.graphics.frames.gpu_load_frame import GPULoadFrame
from ui.pages.graphics.frames.vram_frame import VRAMFrame
from ui.pages.graphics.frames.temperature_frame import TemperatureFrame
from ui.pages.graphics.frames.power_frame import PowerFrame
from ui.pages.graphics.frames.gpu_graph_frame import GPUGraphFrame
from ui.pages.graphics.frames.specs_frame import SpecsFrame

from collectors.gpu import get_gpu_info, get_gpu_extra
from collectors import settings_store

class GraphicsPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")

    self.grid(row=0, column=0, sticky="nsew")

    for i in range(4):
      self.grid_columnconfigure(i, weight=1, uniform="cards")
    self.grid_rowconfigure(2, weight=1)

    page_name = CTk.CTkLabel(self, text="Graphics", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")

    self.gpu_name = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.gpu_name.grid(row=0, column=1, columnspan=3, padx=5, pady=30, sticky="e")

    self.gpu_load_frame = GPULoadFrame(self)
    self.gpu_load_frame.grid(row=1, column=0, sticky="nsew", padx=5)

    self.vram_frame = VRAMFrame(self)
    self.vram_frame.grid(row=1, column=1, sticky="nsew", padx=5)

    self.temperature_frame = TemperatureFrame(self)
    self.temperature_frame.grid(row=1, column=2, sticky="nsew", padx=5)

    self.power_frame = PowerFrame(self)
    self.power_frame.grid(row=1, column=3, sticky="nsew", padx=5)

    self.graph_frame = GPUGraphFrame(self)
    self.graph_frame.grid(row=2, column=0, columnspan=3, sticky="nsew", padx=5, pady=(10, 20))

    self.specs_frame = SpecsFrame(self)
    self.specs_frame.grid(row=2, column=3, sticky="nsew", padx=5, pady=(10, 20))
    
    self.update_gpu()

  def update_colors(self):
    self.graph_frame.update_color()
    
  def update_gpu(self):
    if self.winfo_ismapped():
      gpu = get_gpu_info()
      extra = get_gpu_extra()

      if gpu:
        self.gpu_name.configure(text=f"{gpu['name']} · Driver {gpu['driver']}")
        self.specs_frame.set_value(gpu)
        self.gpu_load_frame.set_value(gpu["load"], gpu["name"])
        self.vram_frame.set_value(gpu["memory_used"], gpu["memory_total"])
        self.temperature_frame.set_value(gpu["temperature"])
        self.graph_frame.update_graph(gpu["load"], gpu["temperature"])
      else:
        self.gpu_name.configure(text="No NVIDIA GPU found")

      if extra:
        self.power_frame.set_value(extra["power"], extra["power_limit"])
        self.specs_frame.set_extra(extra)
    self.after(settings_store.interval_ms(), self.update_gpu)

  def redraw_units(self):
    self.temperature_frame.redraw()
    self.graph_frame.redraw()