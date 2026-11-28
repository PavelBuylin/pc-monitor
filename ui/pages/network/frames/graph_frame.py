import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from collectors.network import get_network_speed
from collectors import settings_store, units

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color
from ui.graph_utils import apply_time_axis

BLUE = "#3b9ae1"
GREEN = "#3fb950"

class GraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.data_recv = deque([0.0] * 60, maxlen=60)
    self.data_sent = deque([0.0] * 60, maxlen=60)

    bg = pick_color(FRAME_BG)

    header = CTk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=15, pady=(10, 0))

    self.title_label = CTk.CTkLabel(header, text="", text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    self.title_label.place(relx=0.5, rely=0.5, anchor="center")

    for text, color in (("Sent", GREEN), ("Received", BLUE)):
      CTk.CTkLabel(header, text=text, text_color=DEFAULT_TEXT, font=("", 12)).pack(side="right", padx=(4, 10))
      CTk.CTkLabel(header, text="━", text_color=color, font=("", 12, "bold")).pack(side="right")

    self.fig = Figure(figsize=(5, 2), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 15)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    (self.line_recv,) = self.ax.plot(self.data_recv, color=BLUE, linewidth=2.5)
    (self.line_sent,) = self.ax.plot(self.data_sent, color=GREEN, linewidth=2.5)

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    self._step = settings_store.interval_s()
    self._unit = units.speed_unit()
    self.refresh_title()

    self.canvas.draw()
    self.update_graph()

  def refresh_title(self):
    apply_time_axis(self.ax, self.title_label, f"Speed, {self._unit}")

  def update_graph(self):
    step = settings_store.interval_s()
    unit = units.speed_unit()

    if step != self._step:
      self._step = step
      self.data_recv.clear()
      self.data_sent.clear()
      self.data_recv.extend([0.0] * 60)
      self.data_sent.extend([0.0] * 60)
      self._unit = unit
      self.refresh_title()
    elif unit != self._unit:
      self._unit = unit
      self.refresh_title()

    usage = get_network_speed()
    self.data_recv.append(usage["recv"])
    self.data_sent.append(usage["sent"])

    recv = [units.speed(v) for v in self.data_recv]
    sent = [units.speed(v) for v in self.data_sent]
    self.line_recv.set_data(range(60), recv)
    self.line_sent.set_data(range(60), sent)

    peak = max(max(recv), max(sent))
    self.ax.set_ylim(0, max(1.0, peak * 1.2))

    self.canvas.draw_idle()
    self.after(settings_store.interval_ms(), self.update_graph)

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()

  def redraw(self):
    self._unit = units.speed_unit()
    self.refresh_title()

    recv = [units.speed(v) for v in self.data_recv]
    sent = [units.speed(v) for v in self.data_sent]
    self.line_recv.set_data(range(60), recv)
    self.line_sent.set_data(range(60), sent)
    self.ax.set_ylim(0, max(1.0, max(max(recv), max(sent)) * 1.2))
    self.canvas.draw_idle()