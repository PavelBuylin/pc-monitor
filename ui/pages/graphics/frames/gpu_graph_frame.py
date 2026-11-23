import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color

BLUE = "#3b9ae1"
ORANGE = "#f0a030"

class GPUGraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.data_load = deque([0.0] * 60, maxlen=60)
    self.data_temp = deque([0.0] * 60, maxlen=60)

    bg = pick_color(FRAME_BG)

    label = CTk.CTkLabel(self, text="Load and temperature, last minute", text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    label.pack(pady=(10, 0), anchor="center")

    self.fig = Figure(figsize=(1, 1), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.set_xlim(0, 59)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    (self.line_load,) = self.ax.plot(self.data_load, color=BLUE, linewidth=2.5, label="GPU, %")
    (self.line_temp,) = self.ax.plot(self.data_temp, color=ORANGE, linewidth=2.5, label="Temperature, °C")
    self.legend = self.ax.legend(loc="upper right", frameon=False, fontsize=8, labelcolor=pick_color(DEFAULT_TEXT))

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))
    self.canvas.draw()

  def update_graph(self, load, temp):
    self.data_load.append(load)
    self.data_temp.append(temp)
    self.line_load.set_data(range(60), self.data_load)
    self.line_temp.set_data(range(60), self.data_temp)
    self.canvas.draw_idle()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()

    for text in self.legend.get_texts():
      text.set_color(pick_color(DEFAULT_TEXT))