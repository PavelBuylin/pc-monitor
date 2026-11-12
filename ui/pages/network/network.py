import customtkinter as CTk
import threading

from collectors.network import get_active_adapter

from ui.colors import DEFAULT_TEXT, TEXT

class NetworkPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    self.grid_columnconfigure(1, weight=1)
    
    self._loading = False
    self.network_result = None
    
    page_name = CTk.CTkLabel(self, text="Network", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")
    
    self.connect_label = CTk.CTkLabel(self, text="Loading...", text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.connect_label.grid(row=0, column=1, padx=5, pady=30, sticky="e", columnspan=2)
    
    self.after(300, self.start_thread)
    self.after(300, self.poll_result)
  
  def start_thread(self):
    if self.winfo_ismapped() and not self._loading:
      self._loading = True
      threading.Thread(target=self.fetch_network, daemon=True).start()
    self.after(5000, self.start_thread)

  def fetch_network(self):
    try:
      self.network_result = get_active_adapter()
    except Exception:
      self.network_result = (None, None)
    finally:
      self._loading = False

  def poll_result(self):
    if self.network_result is not None:
      kind, ip = self.network_result
      self.network_result = None
      if kind is None:
        self.connect_label.configure(text="Disconnected")
      else:
        self.connect_label.configure(text=f"{kind} {ip}")
    self.after(300, self.poll_result)