import customtkinter as CTk

import threading

from ui.colors import FRAME_BG, DEFAULT_TEXT, TEXT
from collectors.network import get_adapters

class AdaptersFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.font = ("", 14)
    self.font_val = ("", 14, "bold")

    self.grid_columnconfigure(0, weight=1)

    label = CTk.CTkLabel(self, text="Adapters", text_color=DEFAULT_TEXT, font=("", 14,))
    label.grid(row=0, column=0, pady=(5, 0), padx=5, sticky="w")

    self.body = CTk.CTkFrame(self, fg_color="transparent")
    self.body.grid(row=1, column=0, pady=(0, 5), padx=5, sticky="nsew")
    self.body.grid_columnconfigure(1, weight=1)

    self._last = None
    self._loading = False
    self._result = None
    self._has_result = False
    self.after(300, self.start_thread)
    self.after(300, self.poll_result)

  def start_thread(self):
    if self.winfo_ismapped() and not self._loading:
      self._loading = True
      threading.Thread(target=self.fetch, daemon=True).start()
    self.after(2000, self.start_thread)

  def fetch(self):
    try:
      self._result = get_adapters()
    except Exception:
      self._result = None
    finally:
      self._has_result = True
      self._loading = False

  def poll_result(self):
    if self._has_result:
      self._has_result = False
      if self._result is not None:
        self.update_adapters(self._result)
    self.after(300, self.poll_result)

  def _row(self, row, text, value, color=None):
    CTk.CTkLabel(self.body, text=text, text_color=DEFAULT_TEXT, font=self.font) \
      .grid(row=row, column=0, pady=3, sticky="w")
    CTk.CTkLabel(self.body, text=value, text_color=color or TEXT, font=self.font_val, anchor="e") \
      .grid(row=row, column=1, pady=3, sticky="e")

  def update_adapters(self, data):
    if data != self._last:
      self._last = data

      for w in self.body.winfo_children():
        w.destroy()

      kinds = [a["kind"] for a in data]
      row = 0
      for a in data:
        title = a["kind"] if kinds.count(a["kind"]) == 1 else f'{a["kind"]} ({a["name"]})'

        CTk.CTkLabel(self.body, text=title, text_color=TEXT, font=self.font_val) \
          .grid(row=row, column=0, columnspan=2, pady=(0, 2), sticky="w")
        row += 1

        if a["up"]:
          if a["signal"] is not None:
            self._row(row, "Signal", f'{a["signal"]} dBm')
            row += 1
          if a["speed"]:
            self._row(row, "Speed", f'{a["speed"]} Mbps')
            row += 1
          self._row(row, "MAC", a["mac"])
          row += 1
        else:
          self._row(row, "Status", "Not connected", "#f0a030")
          row += 1