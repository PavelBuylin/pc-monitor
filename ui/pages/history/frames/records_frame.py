import customtkinter as CTk
from tkinter import ttk

from ui.colors import FRAME_BG, DEFAULT_TEXT
from collectors.history_db import format_time

class RecordsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    CTk.CTkLabel(self, text="Records", text_color=DEFAULT_TEXT, font=("", 12)) \
      .pack(anchor="w", padx=15, pady=(12, 2))

    box = CTk.CTkFrame(self, fg_color="transparent")
    box.pack(fill="both", expand=True, padx=10, pady=(0, 10))

    columns = ("time", "cpu", "ram", "disk")
    self.tree = ttk.Treeview(box, columns=columns, show="headings", selectmode="none", height=3)
    for col, text in zip(columns, ("Time", "CPU", "RAM", "Disk")):
      self.tree.heading(col, text=text, anchor="w")
      self.tree.column(col, anchor="w", width=60, minwidth=40, stretch=True)

    self.tree.pack(fill="both", expand=True)

  def set_data(self, records):
    self.tree.delete(*self.tree.get_children())
    for ts, cpu, ram, disk in records:
      self.tree.insert("", "end", values=(format_time(ts, seconds=True), f"{cpu:.0f}%", f"{ram:.0f}%", f"{disk:.0f}%"))