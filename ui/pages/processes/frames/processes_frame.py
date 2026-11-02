import customtkinter as CTk
from tkinter import ttk
import threading

from ui.colors import FRAME_BG
from collectors.processes import get_processes

class ProcessesFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)
    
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
    self.tree.column("pid", width=80, stretch=False)
    self.tree.column("cpu", width=335, stretch=False)
    self.tree.column("ram", width=85, stretch=False)
    self.tree.column("status", width=100, stretch=False)
    
    for col, text in [("name", "Name"), ("pid", "PID"), ("cpu", "CPU"), ("ram", "RAM"), ("status", "Status")]:
      self.tree.heading(col, text=text)
    
    self.tree.bind("<Button-1>", lambda event: "break" if self.tree.identify_region(event.x, event.y) == "separator" else None)
    self.tree.pack(fill="both", expand=True, padx=10, pady=10)
  
  def start_tread(self):
    thread = threading.Thread(target=self.set_processes)
    thread.daemon = True
    thread.start()
  
  def set_processes(self):
    processes = get_processes()
    
    self.after(0, self.display_data, processes)
  
  def display_data(self, data):
    for row in self.tree.get_children():
      self.tree.delete(row)
    
    for process in data:
      self.tree.insert("", CTk.END, values=(process["name"], process["pid"], process["cpu"], process["ram"], process["status"]))