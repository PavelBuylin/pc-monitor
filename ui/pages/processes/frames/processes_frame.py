import customtkinter as CTk
from tkinter import ttk
import threading
from operator import itemgetter

from ui.colors import FRAME_BG, TABLE_TEXT, TABLE_HEADING, TABLE_SELECTED

from collectors.processes import get_processes

class ProcessesFrame(CTk.CTkFrame):
  def __init__(self, master, selected_label, total_label):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    self.selected_pid = None
    
    self.selected_label = selected_label
    self.total_label = total_label

    self.processes = []
    self._loading = False
    self.sort_by = "cpu"
    self.query = ""

    self.style = ttk.Style()
    self.style.theme_use("default")
    self.apply_theme()
    
    self.after(20, self.setup_treeview)

    self.after(300, self.auto_update)
  
  def setup_treeview(self):
    columns = ("name", "pid", "cpu", "ram", "status")
    self.tree = ttk.Treeview(self, columns=columns, show="headings")
    
    self.tree.column("name", width=210, stretch=False)
    self.tree.column("pid", width=80, stretch=False, anchor="center")
    self.tree.column("cpu", width=313, stretch=False, anchor="center")
    self.tree.column("ram", width=85, stretch=False, anchor="center")
    self.tree.column("status", width=100, stretch=False, anchor="center")
    
    for col, text in [("name", "Name"), ("pid", "PID"), ("cpu", "CPU"), ("ram", "RAM"), ("status", "Status")]:
      self.tree.heading(col, text=text)
    
    self.tree.bind("<Button-1>", lambda event: "break" if self.tree.identify_region(event.x, event.y) == "separator" else None)
    self.tree.bind("<<TreeviewSelect>>", self.on_row_select)
    self.tree.pack(fill="both", expand=True, padx=10, pady=10)
  
  def on_row_select(self, event=None):
    selected_items = self.tree.selection()
    for item_id in selected_items:
      item_data = self.tree.item(item_id)
      values = item_data["values"]
      self.selected_label.configure(text=f"Selected: {values[0]} (PID {values[1]})")
      self.selected_pid = values[1]

  def auto_update(self):
    if self.winfo_ismapped():
      self.start_thread()
    self.after(2000, self.auto_update)
  
  def start_thread(self):
    if self._loading:
      return
    self._loading = True
    threading.Thread(target=self.set_processes, daemon=True).start()
  
  def set_processes(self):
    try:
      self.processes = get_processes()
      self.sort_processes()
    finally:
      self._loading = False
    self.after(0, self.refresh_view)
  
  def display_data(self, data):
    existing = getattr(self, "rows", {})
    new_rows = {}
    seen = set()

    for index, p in enumerate(data):
      values = (p["name"], p["pid"], self.cpu_bar(p["cpu"]),
                f"{p['ram']:.1f} MB", p["status"])
      pid = p["pid"]
      seen.add(pid)

      if pid in existing:
        item = existing[pid]
        if self.tree.item(item, "values") != tuple(str(v) for v in values):
          self.tree.item(item, values=values)
      else:
        item = self.tree.insert("", "end", values=values)
      new_rows[pid] = item
      self.tree.move(item, "", index)

    for pid, item in existing.items():
      if pid not in seen:
        self.tree.delete(item)

    self.rows = new_rows
  
  def cpu_bar(self, percent, width=20):
    filled = round(percent / 100 * width)
    return "█" * filled + "░" * (width - filled) + f" {percent:.0f}%"
  
  def filter_data(self, event, filter_entry):
    self.query = filter_entry.get().lower()
    self.refresh_view()

  def refresh_view(self):
    if self.query:
      data = [p for p in self.processes
              if any(self.query in str(v).lower() for v in p.values())]
    else:
      data = self.processes
    self.display_data(data)
    self.total_label.configure(text=f"Total: {len(self.processes)}")

  def change_sort(self, option):
    self.sort_by = option.lower()
    self.sort_processes()
    self.refresh_view()

  def sort_processes(self):
    self.processes.sort(key=itemgetter(f"{self.sort_by}".lower()), reverse=True)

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