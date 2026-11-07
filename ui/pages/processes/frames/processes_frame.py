import customtkinter as CTk
from tkinter import ttk
import threading
from operator import itemgetter

from ui.colors import FRAME_BG

from collectors.processes import get_processes

class ProcessesFrame(CTk.CTkFrame):
  def __init__(self, master, selected_label):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    self.selected_pid = None
    
    self.selected_label = selected_label

    self.processes = []
    self.sort_by = "cpu"
    self.query = ""
    
    self.style = ttk.Style()
    self.style.theme_use("default")
    self.style.configure("Treeview", background="#2b2b2b", foreground="#e6e6e6",fieldbackground="#2b2b2b", rowheight=32, borderwidth=0)
    self.style.configure("Treeview.Heading", background="#2b2b2b", foreground="#a3a3a3", relief="flat")
    self.style.map("Treeview", background=[("selected", "#243b55")])
    
    self.after(20, self.setup_treeview)
    self.update_idletasks()
    
    self.after(300, self.start_tread)
  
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
  
  def start_tread(self):
    thread = threading.Thread(target=self.set_processes)
    thread.daemon = True
    thread.start()
  
  def set_processes(self):
    self.processes = get_processes()
    self.sort_processes()
    self.after(0, self.refresh_view)
  
  def display_data(self, data):
    for row in self.tree.get_children():
      self.tree.delete(row)
    
    for process in data:
      self.tree.insert("", CTk.END, values=(process["name"], process["pid"], self.cpu_bar(process["cpu"]), f"{process["ram"]} MB", process["status"]))
  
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

  def change_sort(self, option):
    self.sort_by = option.lower()
    self.sort_processes()
    self.refresh_view()

  def sort_processes(self):
    self.processes.sort(key=itemgetter(f"{self.sort_by}".lower()), reverse=True)