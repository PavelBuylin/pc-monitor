import queue

from PIL import Image, ImageDraw

try:
  import pystray
  HAS_TRAY = True
except Exception:
  HAS_TRAY = False

def make_icon():
  img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
  d = ImageDraw.Draw(img)
  d.rounded_rectangle((4, 4, 60, 60), radius=12, fill=(31, 106, 165, 255))
  for i, h in enumerate((22, 36, 28)):
    x = 16 + i * 13
    d.rectangle((x, 50 - h, x + 8, 50), fill="white")
  return img

class Tray:
  def __init__(self):
    self.events = queue.Queue()
    self.icon = None

  def start(self):
    if not HAS_TRAY:
      return False
    if self.icon is not None:
      return True
    try:
      self.icon = pystray.Icon(
        "pcmonitor", make_icon(), "PC Monitor",
        menu=pystray.Menu(
          pystray.MenuItem("Show", lambda *_: self.events.put("show"), default=True),
          pystray.MenuItem("Quit", lambda *_: self.events.put("quit")),
        ),
      )
      self.icon.run_detached()
      return True
    except Exception:
      self.icon = None
      return False

  def stop(self):
    if self.icon is not None:
      try:
        self.icon.stop()
      except Exception:
        pass
      self.icon = None