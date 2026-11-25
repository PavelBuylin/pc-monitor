import customtkinter as CTk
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

    header = CTk.CTkFrame(self, fg_color="transparent")
    header.pack(fill="x", padx=15, pady=(12, 0))

    CTk.CTkLabel(header, text="Load over the last day", text_color=DEFAULT_TEXT,
                 font=("", 12)).pack(side="left")

    for text, color in (("RAM", GREEN), ("CPU", BLUE)):
      CTk.CTkLabel(header, text=text, text_color=DEFAULT_TEXT, font=("", 12)).pack(side="right", padx=(4, 10))
      CTk.CTkLabel(header, text="━", text_color=color, font=("", 12, "bold")).pack(side="right")

    bg = pick_color(FRAME_BG)
    self.fig = Figure(figsize=(1, 1), dpi=100, facecolor=bg)
    self.ax = self.fig.add_subplot(111)
    self.ax.set_facecolor(bg)
    self.ax.set_ylim(0, 100)
    self.ax.set_xlim(0, len(CPU) - 1)
    self.ax.set_yticks([0, 25, 50, 75, 100])
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    for spine in self.ax.spines.values():
      spine.set_visible(False)
    self.ax.plot(CPU, color=BLUE, linewidth=2.5)
    self.ax.plot(RAM, color=GREEN, linewidth=3)
    self.fig.tight_layout(pad=1)

    self.canvas = FigureCanvasTkAgg(self.fig, master=self)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
    self.canvas.draw()

  def update_color(self):
    bg = pick_color(FRAME_BG)
    self.fig.set_facecolor(bg)
    self.ax.set_facecolor(bg)
    self.ax.grid(axis="y", color=pick_color(GRID), linewidth=1)
    self.canvas.get_tk_widget().configure(bg=bg)
    self.canvas.draw_idle()