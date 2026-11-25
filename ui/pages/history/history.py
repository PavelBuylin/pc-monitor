import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, TEXT

from ui.pages.history.frames.toolbar_frame import ToolbarFrame
from ui.pages.history.frames.history_graph_frame import HistoryGraphFrame
from ui.pages.history.frames.stats_frame import StatsFrame
from ui.pages.history.frames.records_frame import RecordsFrame
from ui.pages.history.frames.alerts_frame import AlertsFrame

class HistoryPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")

    self.grid(row=0, column=0, sticky="nsew")

    for i in range(3):
      self.grid_columnconfigure(i, weight=1, uniform="cards")
    self.grid_rowconfigure(2, weight=3)
    self.grid_rowconfigure(3, weight=2)

    page_name = CTk.CTkLabel(self, text="History", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")

    self.db_info = CTk.CTkLabel(self, text="Records in database: 17,280 · since 17.11.2026",
                                text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.db_info.grid(row=0, column=1, columnspan=2, padx=5, pady=30, sticky="e")

    self.toolbar = ToolbarFrame(self)
    self.toolbar.grid(row=1, column=0, columnspan=3, sticky="ew", padx=5)

    self.graph_frame = HistoryGraphFrame(self)
    self.graph_frame.grid(row=2, column=0, columnspan=2, sticky="nsew", padx=5, pady=(15, 5))

    self.stats_frame = StatsFrame(self)
    self.stats_frame.grid(row=2, column=2, sticky="nsew", padx=5, pady=(15, 5))

    self.records_frame = RecordsFrame(self)
    self.records_frame.grid(row=3, column=0, columnspan=2, sticky="nsew", padx=5, pady=(5, 20))

    self.alerts_frame = AlertsFrame(self)
    self.alerts_frame.grid(row=3, column=2, sticky="nsew", padx=5, pady=(5, 20))

  def update_colors(self):
    self.graph_frame.update_color()