import customtkinter as CTk
import platform
import queue

from ui.window_settings import WindowSettings
from ui.sidebar_frame import SidebarFrame
from ui.page_container import PageContainer
from ui.pages.dashboard.dashboard import DashboardPage
from ui.pages.graphics.graphics import GraphicsPage
from ui.pages.processes.processes import ProcessesPage
from ui.pages.network.network import NetworkPage
from ui.pages.history.history import HistoryPage
from ui.pages.settings.settings import SettingsPage
from ui.colors import BG
from ui.tray import Tray

from collectors.processes_worker import start_worker
from collectors.history_db import init_db, record_sample
from collectors import settings_store

class App(CTk.CTk):
  def __init__(self):
    settings_store.load()
    super().__init__(fg_color=BG)
    self.attributes("-alpha", 0.0)
    init_db()

    self.current_page = None
    self.data_queue, self.refresh_event = start_worker()
    theme = settings_store.get("theme")
    CTk.set_appearance_mode(theme if theme in ("Dark", "Light") else "Dark")
    
    WindowSettings(self)
    
    self.sidebar = SidebarFrame(self, self.show_page, self.set_theme)

    self.sidebar.grid(row=0, column=0, sticky="ns")
    
    self.page_container = PageContainer(self)
    
    self.page_dashboard = DashboardPage(self.page_container)
    self.page_container.frames["Dashboard"] = self.page_dashboard
    
    if platform.system() != "Darwin":
      self.page_graphics = GraphicsPage(self.page_container)
      self.page_container.frames["Graphics"] = self.page_graphics
    
    self.page_processes = ProcessesPage(self.page_container, self.data_queue, self.refresh_event)
    self.page_container.frames["Processes"] = self.page_processes
    
    self.page_network = NetworkPage(self.page_container)
    self.page_container.frames["Network"] = self.page_network

    self.page_history = HistoryPage(self.page_container)
    self.page_container.frames["History"] = self.page_history
    
    self.page_settings = SettingsPage(self.page_container, on_units_change=self.redraw_units, on_theme_change=self.set_theme, on_tray_change=self.on_tray_change, on_history_interval=self.reschedule_history, on_history_cleared=self.refresh_history_page, on_reset=self.apply_defaults)
    self.page_container.frames["Settings"] = self.page_settings
        
    self.grid_rowconfigure(0, weight=1)
    self.grid_columnconfigure(1, weight=1)
    
    self.sidebar.select_page("Dashboard")

    self.update_idletasks()
    self.after(300, self.fade_in)

    self.tray = Tray()
    self.protocol("WM_DELETE_WINDOW", self.on_close)
    self.after(300, self.poll_tray)
    self._history_timer = self.after(1000, self.log_history)
  
  def fade_in(self, alpha=0.0):
    alpha = min(alpha + 0.05, 1.0)
    self.attributes("-alpha", alpha)
    if alpha < 1.0:
      self.after(15, lambda: self.fade_in(alpha))
  
  def show_page(self, page_name):
    frames = self.page_container.frames
    if page_name not in frames:
      return

    for name, frame in frames.items():
      if name != page_name:
        frame.grid_remove()
        on_hide = getattr(frame, "on_hide", None)
        if on_hide:
          on_hide()

    frames[page_name].grid()
    self.current_page = page_name

    on_show = getattr(frames[page_name], "on_show", None)
    if on_show:
      on_show()

  def set_theme(self, mode):
    settings_store.set("theme", mode)
    CTk.set_appearance_mode(mode)
    self.sidebar.appearance_mode_option_menu.set(f"Theme: {mode}")
    self.page_settings.interface_frame.theme.select(mode)
    self.update_theme()
  
  def update_theme(self):
    self.page_dashboard.update_colors()
    if hasattr(self, "page_graphics"):
      self.page_graphics.update_colors()
    self.page_network.update_colors()
    self.page_processes.processes_frame.apply_theme()
    self.page_history.update_colors()
  
  def log_history(self):
    try:
      record_sample()
    except Exception:
      pass

    page = self.page_container.frames.get("History")
    if page is not None and self.current_page == "History":
      page.refresh()

    value = settings_store.get("history_interval")
    value = value if value in (5, 10, 30) else 10
    self._history_timer = self.after(value * 1000, self.log_history)

  def reschedule_history(self):
    self.after_cancel(self._history_timer)
    self._history_timer = self.after(500, self.log_history)

  def refresh_history_page(self):
    page = self.page_container.frames.get("History")
    if page is not None:
      page.refresh()

  def redraw_units(self):
    for page in self.page_container.frames.values():
      fn = getattr(page, "redraw_units", None)
      if fn:
        fn()

  def on_tray_change(self, enabled):
    if not enabled:
      self.tray.stop()

  def on_close(self):
    if settings_store.get("tray") and self.tray.start():
      self.withdraw()
    else:
      self.quit_app()

  def poll_tray(self):
    try:
      while True:
        event = self.tray.events.get_nowait()
        if event == "show":
          self.deiconify()
          self.lift()
          self.focus_force()
        elif event == "quit":
          self.quit_app()
    except queue.Empty:
      pass
    self.after(300, self.poll_tray)

  def quit_app(self):
    self.tray.stop()
    self.destroy()

  def apply_defaults(self):
    self.set_theme(settings_store.get("theme"))
    self.on_tray_change(False)
    self.redraw_units()
    self.reschedule_history()
    self.refresh_history_page()