import customtkinter as CTk
from tkinter import messagebox

from ui.colors import FRAME_BG, DEFAULT_TEXT
from ui.pages.settings.widgets import SegmentedChoice, SettingRow, CURSOR

from collectors import settings_store, history_db

class HistoryFrame(CTk.CTkFrame):
  def __init__(self, master, on_interval=None, on_cleared=None):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.on_interval = on_interval or (lambda: None)
    self.on_cleared = on_cleared or (lambda: None)

    self.grid_columnconfigure(0, weight=1)

    CTk.CTkLabel(self, text="History", text_color=DEFAULT_TEXT, font=("", 12)) \
      .grid(row=0, column=0, columnspan=2, padx=20, pady=(15, 0), sticky="w")

    SettingRow.label(self, 1, "Record metrics every")
    self.interval = SegmentedChoice(self, ["5 s", "10 s", "30 s"], f"{settings_store.get('history_interval')} s", command=self.apply_interval)
    SettingRow.place(self.interval, 1)

    SettingRow.label(self, 2, "Keep data for")
    self.keep = SegmentedChoice(self, ["7 days", "30 days", "90 days"], f"{settings_store.get('history_keep')} days", command=self.apply_keep)
    SettingRow.place(self.keep, 2)

    self.size_label = CTk.CTkLabel(self, text="", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.size_label.grid(row=3, column=0, padx=(20, 10), pady=(10, 20), sticky="w")

    self.clear_btn = CTk.CTkButton(self, text="Clear history", width=200, height=44, corner_radius=8, font=("Arial", 14, "bold"), text_color="white", fg_color="#d9534f", hover_color="#c9302c", cursor=CURSOR, command=self.clear)
    self.clear_btn.grid(row=3, column=1, padx=(10, 20), pady=(10, 20), sticky="e")

    self.refresh_size()
    self.after(10000, self.tick)

  def apply_interval(self, option):
    settings_store.set("history_interval", int(option.split()[0]))
    self.on_interval()

  def apply_keep(self, option):
    settings_store.set("history_keep", int(option.split()[0]))
    try:
      history_db.purge()
    except Exception:
      pass
    self.refresh_size()
    self.on_cleared()

  def clear(self):
    if not messagebox.askyesno("Clear history", "Delete all recorded history and alerts?\nThis cannot be undone."):
      return
    try:
      history_db.clear_history()
    except Exception:
      messagebox.showerror("Clear history", "Could not clear the history.")
      return
    self.refresh_size()
    self.on_cleared()

  def refresh_size(self):
    self.size_label.configure(text=f"Takes {history_db.format_size(history_db.db_size())}")

  def tick(self):
    self.refresh_size()
    self.after(10000, self.tick)

  def reset(self):
    self.interval.select(f"{settings_store.get('history_interval')} s")
    self.keep.select(f"{settings_store.get('history_keep')} days")