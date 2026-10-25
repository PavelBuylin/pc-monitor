class WindowSettings:
  def __init__(self, window):
    width = 1100
    height = 660
    window.geometry(f"{width}x{height}")
    window.title("PC Monitor")
    window.resizable(False, False)
    # window.overrideredirect(True)
    
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    
    x = (screen_width // 2) - (width // 2)
    y = (screen_height // 2) - (height // 2)
    
    window.geometry(f"{width}x{height}+{x}+{y}")