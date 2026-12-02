import customtkinter as CTk

from ui.colors import FRAME_BG, DEFAULT_TEXT

class PowerFrame(CTk.CTkFrame):
  def __init__(self, master):
    super().__init__(master, fg_color=FRAME_BG, corner_radius=10)

    self.grid_columnconfigure(0, weight=1)

    label = CTk.CTkLabel(self, text="Power", text_color=DEFAULT_TEXT)
    label.grid(row=0, column=0, padx=10, pady=(10, 3), sticky="w")

    self.label_value = CTk.CTkLabel(self, text="—", font=("Arial", 30, "bold"), width=150, anchor="w")
    self.label_value.grid(row=1, column=0, padx=10, pady=(0, 5), sticky="w")

    self.info = CTk.CTkLabel(self, text="Limit —", text_color=DEFAULT_TEXT, font=("Arial", 11))
    self.info.grid(row=2, column=0, padx=10, pady=(2, 10), sticky="w")

  def set_value(self, power, limit):
    self.label_value.configure(text=f"{power:.0f} W" if power is not None else "—")
    self.info.configure(text=f"Limit {limit:.0f} W" if limit is not None else "Limit —")