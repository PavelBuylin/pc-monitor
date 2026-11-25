import customtkinter as CTk
from collections import deque
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from ui.colors import FRAME_BG, GRID, DEFAULT_TEXT, pick_color

from collectors.cpu import get_cpu_usage

class GraphFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
    self.grid_columnconfigure(0, weight=1)
    
    self.data = deque([0.0] * 60, maxlen=60)
    
    bg = pick_color(FRAME_BG)
    
    label = CTk.CTkLabel(self, text="CPU load, last minute", text_color=DEFAULT_TEXT, font=("", 14, "bold"))
    label.pack(pady=(10, 0), anchor="center")
    
    self.fig = Figure(figsize=(5, 2), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.set_xlim(0, 60)
    self.ax.grid(axis="y", color="#3d3d3d", linewidth=1)
    self.ax.tick_params(colors="#a3a3a3", labelsize=8)
    for spine in self.ax.spines.values():
      spine.set_visible(False)
    (self.line,) = self.ax.plot(self.data, color="#3b9ae1", linewidth=2.5)
    
    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=7)
    
    widget = self.canvas.get_tk_widget()
    widget.configure(bg=bg, highlightthickness=0)
    widget.pack(fill="both", expand=True, padx=10)
    
    self.update_graph()
    
  def update_graph(self):
    usage = get_cpu_usage()
    self.data.append(usage)
    self.line.set_data(range(60), self.data)
    self.canvas.draw_idle()
    
    self.after(1000, self.update_graph)
  
  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(colors=pick_color(DEFAULT_TEXT), labelsize=8)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()