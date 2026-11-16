import customtkinter as CTk

import threading
from tkinter import ttk
from collectors.network import get_connections

from ui.colors import FRAME_BG, DEFAULT_TEXT, TABLE_TEXT, TABLE_HEADING, TABLE_SELECTED

class ActiveConnectionsFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10, height=180)
    self.pack_propagate(False)
    
    self._loading = False
    self.result = None
    self.has_result = False 
    self.connections = []
    
    self.style = ttk.Style()
    self.style.theme_use("default")
    self.apply_theme()
    
    self.tree = None
    
    self.loading_label = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.loading_label.place(relx=0.5, rely=0.5, anchor="center")
    
    label = CTk.CTkLabel(self, text="Active connections", text_color=DEFAULT_TEXT, font=("", 14,))
    label.pack(pady=5, padx=15, anchor="w")
    
    self.setup_treeview()
    
    self.after(300, self.start_thread)
    self.after(300, self.poll_result)
  
  def start_thread(self):
    if self.winfo_ismapped() and not self._loading:
      self._loading = True
      threading.Thread(target=self.fetch, daemon=True).start()
    self.after(3000, self.start_thread)
  
  def fetch(self):
    try:
      self.result = get_connections()
    except Exception:
      self.result = None
    finally:
      self.has_result = True
      self._loading = False
  
  def poll_result(self):
    if self.has_result:
      self.has_result = False
      if self.loading_label is not None:
        self.loading_label.destroy()
        self.loading_label = None
      self.display_data(self.result)
    self.after(300, self.poll_result)
  
  def display_data(self, rows):
    if self.tree is None:
      return

    selected = {tuple(str(v) for v in self.tree.item(i, "values")) for i in self.tree.selection()}

    self.tree.delete(*self.tree.get_children())

    if rows is None:
      self.tree.insert("", "end", values=("Access denied", "", "", ""))
      return

    for r in rows:
      values = (r["process"], r["local"], r["remote"], r["status"])
      item = self.tree.insert("", "end", values=values)
      if tuple(str(v) for v in values) in selected:
        self.tree.selection_add(item)
  
  def setup_treeview(self):
    columns = ("process", "local_add", "remote_add", "status")
    tree = ttk.Treeview(self, columns=columns, show="headings")
    
    tree.column("process", width=180, stretch=False)
    tree.column("local_add", width=220, stretch=False, anchor="center")
    tree.column("remote_add", width=220, stretch=False, anchor="center")
    tree.column("status", width=150, stretch=False, anchor="e")
    
    for col, text in [("process", "Process"), ("local_add", "Local address"), ("remote_add", "Remote address"), ("status", "Status")]:
      tree.heading(col, text=text)
    
    tree.pack(side="left", fill="both", expand=True, padx=(10, 0), pady=10)
    
    self.tree = tree
  
  def pick(self, color):
    if isinstance(color, (tuple, list)):
      return color[0] if CTk.get_appearance_mode() == "Light" else color[1]
    return color
  
  def apply_theme(self):
    bg = self.pick(FRAME_BG)
    fg = self.pick(TABLE_TEXT)
    heading_fg = self.pick(TABLE_HEADING)
    selected = self.pick(TABLE_SELECTED)

    self.style.configure("Treeview", background=bg, foreground=fg, fieldbackground=bg, rowheight=32, borderwidth=0)
    self.style.configure("Treeview.Heading", background=bg, foreground=heading_fg, relief="flat")
    self.style.map("Treeview", background=[("selected", selected)], foreground=[("selected", fg)])
    self.style.map("Treeview.Heading", background=[("active", bg)], foreground=[("active", heading_fg)])