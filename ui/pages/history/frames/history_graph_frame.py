import time
import customtkinter as CTk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color
from collectors.history_db import METRICS, NAMES, PERIODS

COLORS = {"cpu": "#3b9ae1", "ram": "#3fb950", "disk": "#f0a030"}
TITLES = {"hour": "Load over the last hour", "day": "Load over the last day", "week": "Load over the last week"}

class HistoryGraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.period = "day"
    self.metrics = {"cpu": True, "ram": True, "disk": False}
    self.points = None

    bg = pick_color(FRAME_BG)

    header = CTk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=15, pady=(10, 0))

    self.title = CTk.CTkLabel(header, text=TITLES["day"], text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    self.title.place(relx=0.5, rely=0.5, anchor="center")

    self.legend = CTk.CTkFrame(header, fg_color="transparent")
    self.legend.pack(side="right")
    self.build_legend()

    self.fig = Figure(figsize=(1, 1), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    self.fig.subplots_adjust(left=0.07, right=0.98, top=0.95, bottom=0.18)
    
    self.lines = {key: self.ax.plot([], [], color=COLORS[key], linewidth=2.5)[0] for key in METRICS}

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10, pady=(0, 10))
    self.render()

  def build_legend(self):
    for w in self.legend.winfo_children():
      w.destroy()
    for key in reversed(METRICS):
      if self.metrics[key]:
        CTk.CTkLabel(self.legend, text=NAMES[key], text_color=DEFAULT_TEXT, font=("", 12)).pack(side="right", padx=(4, 10))
        CTk.CTkLabel(self.legend, text="━", text_color=COLORS[key], font=("", 12, "bold")).pack(side="right")

  def set_period(self, period):
    self.period = period
    self.title.configure(text=TITLES[period])

  def set_metrics(self, metrics):
    self.metrics = dict(metrics)
    self.build_legend()
    self.render()

  def set_data(self, points):
    self.points = points
    self.render()

  def render(self):
    now = time.time()
    span = PERIODS[self.period]
    p = self.points

    for key, line in self.lines.items():
      if p and p["ts"]:
        line.set_data(p["ts"], p[key])
      else:
        line.set_data([], [])
      line.set_visible(self.metrics[key])

    start = now - span
    self.ax.set_xlim(start, now)
    ticks = [start + span * i / 4 for i in range(5)]
    fmt = "%d.%m" if self.period == "week" else "%H:%M"
    self.ax.set_xticks(ticks)
    self.ax.set_xticklabels([time.strftime(fmt, time.localtime(t)) for t in ticks])
    self.canvas.draw_idle()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()