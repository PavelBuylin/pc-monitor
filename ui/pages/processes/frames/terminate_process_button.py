import customtkinter as CTk
import psutil
import platform

class TerminateProcessButton(CTk.CTkButton):
  def __init__(self, master, processes_frame):
    super().__init__(master, fg_color="#e5484d", corner_radius=10, height=55, font=("Arial", 14, "bold"), text_color="white", text="Terminate process", hover_color="#d64348", cursor=f"{"hand2" if platform.system() != "Darwin" else "pointinghand"}", command=self.terminate_process)
    
    self.grid_columnconfigure(2, weight=1)
    self.processes_frame = processes_frame

  def terminate_process(self):
    selected_pid = self.processes_frame.selected_pid

    if selected_pid:
      try:
        psutil.Process(int(selected_pid)).terminate()
      except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

      self.processes_frame.remove_process(int(selected_pid))
      self.processes_frame.request_update()