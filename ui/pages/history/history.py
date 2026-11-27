import threading
from pathlib import Path
from tkinter import filedialog
import time

import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, TEXT

from ui.pages.history.frames.toolbar_frame import ToolbarFrame
from ui.pages.history.frames.history_graph_frame import HistoryGraphFrame
from ui.pages.history.frames.stats_frame import StatsFrame
from ui.pages.history.frames.records_frame import RecordsFrame
from ui.pages.history.frames.alerts_frame import AlertsFrame

from collectors.history_db import get_history, export_pdf

class HistoryPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.pack_propagate(False)

    self.grid(row=0, column=0, sticky="nsew")

    for i in range(3):
      self.grid_columnconfigure(i, weight=1, uniform="cards", minsize=0)
    self.grid_rowconfigure(2, weight=3, uniform="rows")
    self.grid_rowconfigure(3, weight=2, uniform="rows")

    self.period = "day"
    self.metrics = {"cpu": True, "ram": True, "disk": False}
    self._loading = False
    self._pending = False
    self._result = None
    self._has_result = False
    self._export_msg = None
    self._info_text = ""

    page_name = CTk.CTkLabel(self, text="History", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")

    self.db_info = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.db_info.grid(row=0, column=1, columnspan=2, padx=5, pady=30, sticky="e")

    self.toolbar = ToolbarFrame(self, on_period=self.set_period, on_metric=self.set_metric, on_pdf=self.export_pdf)
    self.toolbar.grid(row=1, column=0, columnspan=3, sticky="ew", padx=5)

    self.graph_frame = HistoryGraphFrame(self)
    self.graph_frame.grid(row=2, column=0, columnspan=2, sticky="nsew", padx=5, pady=(15, 5))

    self.stats_frame = StatsFrame(self)
    self.stats_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=(15, 5))

    self.records_frame = RecordsFrame(self)
    self.records_frame.grid(row=3, column=0, columnspan=2, sticky="nsew", padx=5, pady=(5, 20))

    self.alerts_frame = AlertsFrame(self)
    self.alerts_frame.grid(row=3, column=2, sticky="nsew", padx=5, pady=(5, 20))

    self.after(500, self.refresh)
    self.after(300, self.poll_result)
    self.after(10000, self.auto_refresh)

  def set_period(self, key):
    self.period = key
    self.graph_frame.set_period(key)
    self.refresh()

  def set_metric(self, key, enabled):
    self.metrics[key] = enabled
    self.graph_frame.set_metrics(self.metrics)

  def on_show(self):
    self.refresh()

  def auto_refresh(self):
    self.refresh()
    self.after(10000, self.auto_refresh)

  def refresh(self):
    if self._loading:
      self._pending = True
      return
    self._loading = True
    threading.Thread(target=self._fetch, args=(self.period,), daemon=True).start()

  def _fetch(self, period):
    try:
      result = (period, get_history(period))
    except Exception:
      result = None
    self._result = result
    self._has_result = True
    self._loading = False

  def poll_result(self):
    if self._has_result:
      self._has_result = False
      if self._result is not None:
        if self._result[0] == self.period:
          self.display(self._result[1])
        else:
          self.refresh()

    if self._pending and not self._loading:
      self._pending = False
      self.refresh()

    if self._export_msg:
      msg, self._export_msg = self._export_msg, None
      self.db_info.configure(text=msg)
      self.after(4000, lambda: self.db_info.configure(text=self._info_text))

    self.after(300, self.poll_result)

  def display(self, data):
    since = time.strftime("%d.%m.%Y", time.localtime(data["since"])) if data["since"] else "—"
    self._info_text = f"Records in database: {data['count']:,} · since {since}"
    self.db_info.configure(text=self._info_text)

    self.graph_frame.set_data(data["points"])
    self.stats_frame.set_data(data["stats"], data["peak"])
    self.records_frame.set_data(data["records"])
    self.alerts_frame.set_data(data["alerts"])

  def export_pdf(self):
    self._export(export_pdf, ".pdf", [("PDF files", "*.pdf")])

  def _export(self, func, ext, types):
    path = filedialog.asksaveasfilename(defaultextension=ext, filetypes=types, initialfile=f"history_{self.period}{ext}")
    if not path:
      return
    self.db_info.configure(text="Exporting...")
    threading.Thread(target=self._export_worker, args=(func, path, self.period), daemon=True).start()

  def _export_worker(self, func, path, period):
    try:
      func(path, period)
      self._export_msg = f"Saved: {Path(path).name}"
    except Exception:
      self._export_msg = "Export failed"

  def update_colors(self):
    self.graph_frame.update_color()