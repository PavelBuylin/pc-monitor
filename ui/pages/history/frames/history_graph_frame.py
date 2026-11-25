import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color

BLUE = "#3b9ae1"
GREEN = "#3fb950"

CPU = [12, 16, 38, 62, 32, 70, 46, 28, 52, 38, 80, 52, 30, 46, 40]
RAM = [48, 49, 50, 52, 51, 53, 52.5, 52, 54, 53, 55, 54, 53, 54, 53.5]

class HistoryGraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.data_cpu = deque(CPU, maxlen=len(CPU))
    self.data_ram = deque(RAM, maxlen=len(RAM))
    self.points = len(CPU)

    bg = pick_color(FRAME_BG)

    header = CTk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=15, pady=(10, 0))

    CTk.CTkLabel(header, text="Load over the last day", text_color=DEFAULT_TEXT, font=("", 14, "bold")).place(relx=0.5, rely=0.5, anchor="center")

    for text, color in (("RAM", GREEN), ("CPU", BLUE)):
      CTk.CTkLabel(header, text=text, text_color=DEFAULT_TEXT, font=("", 12)).pack(side="right", padx=(4, 10))
      CTk.CTkLabel(header, text="━", text_color=color, font=("", 12, "bold")).pack(side="right")

    self.fig = Figure(figsize=(1, 1), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.set_xlim(0, self.points - 1)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)

    (self.line_cpu,) = self.ax.plot(self.data_cpu, color=BLUE, linewidth=2.5)
    (self.line_ram,) = self.ax.plot(self.data_ram, color=GREEN, linewidth=2.5)

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=(0, 10))
    self.canvas.draw()
    
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10)

  def update_graph(self, cpu, ram):
    self.data_cpu.append(cpu)
    self.data_ram.append(ram)
    self.line_cpu.set_data(range(self.points), self.data_cpu)
    self.line_ram.set_data(range(self.points), self.data_ram)
    self.canvas.draw_idle()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()