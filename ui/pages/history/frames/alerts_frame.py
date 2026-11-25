import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT

ORANGE = "#f0a030"

ALERTS = [
  ("14:32", "CPU 94% > 90%"),
  ("11:05", "Disk C: 73% > 70%"),
  ("09:47", "RAM 82% > 80%"),
]

class AlertsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    CTk.CTkLabel(self, text="Alert log", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=15, pady=(12, 5), sticky="w")

    for row, (time, text) in enumerate(ALERTS, start=1):
      CTk.CTkLabel(self, text=time, text_color=ORANGE, font=("", 14, "bold")) \
        .grid(row=row, column=0, padx=(15, 5), pady=4, sticky="w")
      CTk.CTkLabel(self, text=f"· {text}", text_color=TEXT, font=("", 14)) \
        .grid(row=row, column=1, padx=(0, 15), pady=4, sticky="w")