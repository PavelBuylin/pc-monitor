import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color
from ui.graph_utils import apply_time_axis

from collectors import settings_store, units

BLUE = "#3b9ae1"
ORANGE = "#f0a030"

class GPUGraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.data_load = deque([0.0] * 60, maxlen=60)
    self.data_temp = deque([0.0] * 60, maxlen=60)

    bg = pick_color(FRAME_BG)

    header = CTk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=15, pady=(10, 0))

    self.title_label = CTk.CTkLabel(header, text="", text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    self.title_label.place(relx=0.5, rely=0.5, anchor="center")

    self.temp_legend = None
    for text, color in (("Temperature, °C", ORANGE), ("GPU, %", BLUE)):
      lbl = CTk.CTkLabel(header, text=text, text_color=DEFAULT_TEXT, font=("", 12))
      lbl.pack(side="right", padx=(4, 10))
      CTk.CTkLabel(header, text="━", text_color=color, font=("", 12, "bold")).pack(side="right")
      if color == ORANGE:
        self.temp_legend = lbl

    self.fig = Figure(figsize=(1, 1), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    (self.line_load,) = self.ax.plot(self.data_load, color=BLUE, linewidth=2.5)
    (self.line_temp,) = self.ax.plot(self.data_temp, color=ORANGE, linewidth=2.5)

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    self.prefix = "Load and temperature"
    self._step = settings_store.interval_s()
    self._unit = units.temp_unit()
    apply_time_axis(self.ax, self.title_label, self.prefix)
    self.refresh_legend()
    self.canvas.draw()

  def refresh_legend(self):
    if self.temp_legend is not None:
      self.temp_legend.configure(text=f"Temperature, {self._unit}")

  def update_graph(self, load, temp):
    step = settings_store.interval_s()
    unit = units.temp_unit()

    if step != self._step:
      self._step = step
      self.data_load.clear()
      self.data_temp.clear()
      self.data_load.extend([0.0] * 60)
      self.data_temp.extend([0.0] * 60)
      apply_time_axis(self.ax, self.title_label, self.prefix)

    if unit != self._unit:
      self._unit = unit
      self.refresh_legend()

    self.data_load.append(load)
    self.data_temp.append(temp)

    temps = [units.temp(v) for v in self.data_temp]
    self.line_load.set_data(range(60), self.data_load)
    self.line_temp.set_data(range(60), temps)
    self.ax.set_ylim(0, max(100, max(temps) * 1.1))
    self.canvas.draw_idle()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()

  def redraw(self):
    unit = units.temp_unit()
    if unit != self._unit:
      self._unit = unit
      self.refresh_legend()

    temps = [units.temp(v) for v in self.data_temp]
    self.line_temp.set_data(range(60), temps)
    self.ax.set_ylim(0, max(100, max(temps) * 1.1))
    self.canvas.draw_idle()