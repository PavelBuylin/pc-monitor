import math
import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color
from ui.graph_utils import apply_time_axis

from collectors.cpu import get_cpu_usage
from collectors.cpu_temp import get_cpu_temp, is_supported
from collectors import settings_store, units

BLUE = "#3b9ae1"
ORANGE = "#f0a030"
NAN = float("nan")


class GraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.data = deque([0.0] * 60, maxlen=60)
    self.data_temp = deque([NAN] * 60, maxlen=60)
    self.has_temp = False

    bg = pick_color(FRAME_BG)

    header = CTk.CTkFrame(self, fg_color="transparent", height=28)
    header.pack(fill="x", padx=15, pady=(10, 0))
    header.pack_propagate(False)

    self.title_label = CTk.CTkLabel(header, text="", text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    self.title_label.place(relx=0.5, rely=0.5, anchor="center")

    self.legend = CTk.CTkFrame(header, fg_color="transparent")
    self.temp_text = CTk.CTkLabel(self.legend, text="", text_color=DEFAULT_TEXT, font=("", 12))
    self.temp_dash = CTk.CTkLabel(self.legend, text="━", text_color=ORANGE, font=("", 12, "bold"))
    self.load_text = CTk.CTkLabel(self.legend, text="CPU, %", text_color=DEFAULT_TEXT, font=("", 12))
    self.load_dash = CTk.CTkLabel(self.legend, text="━", text_color=BLUE, font=("", 12, "bold"))

    self.fig = Figure(figsize=(5, 2), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    (self.line,) = self.ax.plot(self.data, color=BLUE, linewidth=2.5)
    (self.line_temp,) = self.ax.plot(self.data_temp, color=ORANGE, linewidth=2.5)

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    self._step = settings_store.interval_s()
    self._unit = units.temp_unit()
    self.refresh_title()
    self.refresh_legend()
    self.canvas.draw()
    self.update_graph()

  def refresh_title(self):
    prefix = "CPU load and temperature" if self.has_temp else "CPU load"
    apply_time_axis(self.ax, self.title_label, prefix)

  def refresh_legend(self):
    for w in (self.temp_dash, self.temp_text, self.load_dash, self.load_text):
      w.pack_forget()

    if self.has_temp:
      self.title_label.place_configure(relx=0.0, anchor="w")
      self.legend.pack(side="right")
      self.temp_text.configure(text=f"Temperature, {self._unit}")
      self.temp_text.pack(side="right", padx=(4, 0))
      self.temp_dash.pack(side="right")
      self.load_text.pack(side="right", padx=(4, 10))
      self.load_dash.pack(side="right")
    else:
      self.legend.pack_forget()
      self.title_label.place_configure(relx=0.5, anchor="center")

    self.title_label.lift()

  def update_graph(self):
    step = settings_store.interval_s()
    if step != self._step:
      self._step = step
      self.data.clear()
      self.data.extend([0.0] * 60)
      self.data_temp.clear()
      self.data_temp.extend([NAN] * 60)
      self.refresh_title()

    temp = get_cpu_temp() if is_supported() else None
    self.data.append(get_cpu_usage())
    self.data_temp.append(temp if temp is not None else NAN)

    if temp is not None and not self.has_temp:
      self.has_temp = True
      self.refresh_title()
      self.refresh_legend()

    self.draw_lines()
    self.after(settings_store.interval_ms(), self.update_graph)

  def draw_lines(self):
    self.line.set_data(range(60), self.data)
    temps = [v if math.isnan(v) else units.temp(v) for v in self.data_temp]
    self.line_temp.set_data(range(60), temps)
    valid = [v for v in temps if not math.isnan(v)]
    self.ax.set_ylim(0, max(100, max(valid) * 1.1) if valid else 100)
    self.canvas.draw_idle()

  def redraw(self):
    self._unit = units.temp_unit()
    if self.has_temp:
      self.refresh_legend()
    self.draw_lines()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()
