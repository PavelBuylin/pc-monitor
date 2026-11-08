import customtkinter as CTk

from ui.colors import DEFAULT_TEXT, TEXT
from ui.pages.processes.frames.filter_entry import FilterEntry
from ui.pages.processes.frames.sort_option_menu import SortOptionMenu
from ui.pages.processes.frames.update_button import UpdateButton
from ui.pages.processes.frames.terminate_process_button import TerminateProcessButton
from ui.pages.processes.frames.processes_frame import ProcessesFrame

from collectors.processes import get_processes

class ProcessesPage(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color="transparent")
    
    self.grid(row=0, column=0, sticky="nsew")
    self.grid_columnconfigure(0, weight=1)
    self.grid_rowconfigure(2, weight=1)
    
    page_name = CTk.CTkLabel(self, text="Processes", text_color=TEXT, font=("Arial", 24, "bold"))
    page_name.grid(row=0, column=0, pady=30, sticky="w")
    
    self.total_label = CTk.CTkLabel(self, text=f"Total: {len(get_processes())}",text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.total_label.grid(row=0, column=1, padx=5, pady=30, sticky="e", columnspan=2)
    
    filter_entry = FilterEntry(self)
    filter_entry.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
    
    self.selected_label = CTk.CTkLabel(self, text="Not selected",text_color=DEFAULT_TEXT, font=("Arial", 14))
    self.selected_label.grid(row=3, column=0, padx=5, pady=30, sticky="w")
    
    sort_option_menu = SortOptionMenu(self, on_change=lambda option: self.processes_frame.change_sort(option))
    sort_option_menu.grid(row=1, column=1, padx=5, pady=5, sticky="e")
    
    self.processes_frame = ProcessesFrame(self, self.selected_label, self.total_label)
    self.processes_frame.grid(row=2, column=0, padx=5, pady=(10, 0), columnspan=3, sticky="nsew")
    
    update_button = UpdateButton(self, self.processes_frame.update_processes)
    update_button.grid(row=1, column=2, padx=5, pady=5, sticky="e")
    
    filter_entry.bind("<KeyRelease>", lambda event: self.processes_frame.filter_data(event, filter_entry))
        
    terminate_process_button = TerminateProcessButton(self, self.processes_frame)
    terminate_process_button.grid(row=3, column=2, padx=5, pady=5, sticky="e")