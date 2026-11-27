import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT
from collectors.history_db import ALERTS_LIMIT, format_time

ORANGE = "#f0a030"

class AlertsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    CTk.CTkLabel(self, text="Alert log", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=15, pady=(12, 5), sticky="w")

    self.empty = CTk.CTkLabel(self, text="No alerts", text_color=DEFAULT_TEXT, font=("", 14))
    self.empty.grid(row=1, column=0, columnspan=2, padx=15, pady=4, sticky="w")

    self.rows = []
    for row in range(ALERTS_LIMIT):
      time_label = CTk.CTkLabel(self, text="", text_color=ORANGE, font=("", 14, "bold"))
      text_label = CTk.CTkLabel(self, text="", text_color=TEXT, font=("", 14))
      time_label.grid(row=row + 1, column=0, padx=(15, 5), pady=4, sticky="w")
      text_label.grid(row=row + 1, column=1, padx=(0, 15), pady=4, sticky="w")
      self.rows.append((time_label, text_label))

  def set_data(self, alerts):
    if alerts:
      self.empty.grid_remove()
    else:
      self.empty.grid()

    for i, (time_label, text_label) in enumerate(self.rows):
      if i < len(alerts):
        ts, text = alerts[i]
        time_label.configure(text=format_time(ts))
        text_label.configure(text=f"· {text}")
      else:
        time_label.configure(text="")
        text_label.configure(text="")