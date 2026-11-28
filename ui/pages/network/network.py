import customtkinter as CTk
import threading

from collectors.network import get_active_adapter, get_network_speed, get_session_totals, format_bytes
from collectors import settings_store

from ui.pages.network.frames.received_frame import ReceivedFrame
from ui.pages.network.frames.sent_frame import SentFrame
from ui.pages.network.frames.all_received_frame import AllReceivedFrame
from ui.pages.network.frames.all_sent_frame import AllSentFrame
from ui.pages.network.frames.graph_frame import GraphFrame
from ui.pages.network.frames.adapters_frame import AdaptersFrame
from ui.pages.network.frames.active_connections_frame import ActiveConnectionsFrame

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
    self.connect_label.grid(row=0, column=4, padx=5, pady=30, sticky="e", columnspan=4)

    self.grid_rowconfigure(2, weight=1)

    self.received_frame = ReceivedFrame(self)
    self.received_frame.grid(row=1, column=0, sticky="ew", padx=5, columnspan=2)
    
    self.sent_frame = SentFrame(self)
    self.sent_frame.grid(row=1, column=2, sticky="ew", padx=5, columnspan=2)
    
    self.all_received_frame = AllReceivedFrame(self)
    self.all_received_frame.grid(row=1, column=4, sticky="ew", padx=5, columnspan=2)

    self.all_sent_frame = AllSentFrame(self)
    self.all_sent_frame.grid(row=1, column=6, sticky="ew", padx=5, columnspan=2)

    for i in range(8):
      self.grid_columnconfigure(i, weight=1, uniform="cards")

    self.graph_frame = GraphFrame(self)
    self.graph_frame.grid(row=2, column=0, sticky="nsew", columnspan=5, padx=5, pady=(10, 10))

    adapters_frame = AdaptersFrame(self)
    adapters_frame.grid(row=2, column=5, columnspan=3, sticky="nsew", padx=5, pady=(10, 10))

    active_connections_frame = ActiveConnectionsFrame(self)
    active_connections_frame.grid(row=3, column=0, sticky="ew", padx=5, pady=(0, 20), columnspan=8)
    
    self.after(300, self.start_thread)
    self.after(300, self.poll_result)
    
    self.update_network()
  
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
  
  def update_network(self):
    if self.winfo_ismapped():
      speed = get_network_speed()
      self.received_frame.set_value(speed["recv"])
      self.sent_frame.set_value(speed["sent"])
      
      totals = get_session_totals()
      self.all_received_frame.set_value(format_bytes(totals["recv"]))
      self.all_sent_frame.set_value(format_bytes(totals["sent"]))
    self.after(settings_store.interval_ms(), self.update_network)
  
  def update_colors(self):
    self.graph_frame.update_color()

  def redraw_units(self):
    self.received_frame.redraw()
    self.sent_frame.redraw()
    self.graph_frame.redraw()