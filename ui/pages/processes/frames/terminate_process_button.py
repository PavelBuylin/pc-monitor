import customtkinter as CTk
import psutil

class TerminateProcessButton(CTk.CTkButton):
  def __init__(self, master, processes_frame):
    super().__init__(master, fg_color="#e5484d", corner_radius=10, height=55, font=("Arial", 14, "bold"), text_color="white", text="Terminate process", hover_color="#d64348", cursor="pointinghand", command=self.terminate_process)
    
    self.grid_columnconfigure(2, weight=1)
    self.processes_frame = processes_frame

  def terminate_process(self):
    selected_pid = self.processes_frame.selected_pid

    if selected_pid:
      psutil.Process(selected_pid).terminate()