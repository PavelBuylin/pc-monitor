import json
import os
import platform
from pathlib import Path

DEFAULTS = {"refresh": 2, "temp_unit": "°C", "speed_unit": "MB/s", "theme": "Dark", "tray": False, "history_interval": 10, "history_keep": 30}

def _config_dir():
  system = platform.system()
  if system == "Windows":
    base = Path(os.environ.get("APPDATA", Path.home()))
  elif system == "Darwin":
    base = Path.home() / "Library" / "Application Support"
  else:
    base = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
  return base / "PCMonitor"

PATH = _config_dir() / "settings.json"
_data = dict(DEFAULTS)

def _read():
  try:
    data = json.loads(PATH.read_text(encoding="utf-8"))
    return data if isinstance(data, dict) else {}
  except (OSError, ValueError):
    return {}

def load():
  _data.update(_read())

def get(key):
  return _data.get(key, DEFAULTS.get(key))

def set(key, value):
  _data[key] = value
  try:
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text(json.dumps(_data, indent=2), encoding="utf-8")
  except OSError:
    pass

def interval_ms():
  value = get("refresh")
  return int(value) * 1000 if value in (1, 2, 5) else 2000

def read_refresh_from_disk():
  value = _read().get("refresh", DEFAULTS["refresh"])
  return value if value in (1, 2, 5) else 2

def interval_s():
  return interval_ms() // 1000

def window_title(prefix):
  total = 60 * interval_s()
  span = "last minute" if total == 60 else f"last {total // 60} minutes"
  return f"{prefix}, {span}" if prefix else span.capitalize()

def reset():
  _data.clear()
  _data.update(DEFAULTS)
  try:
    PATH.parent.mkdir(parents=True, exist_ok=True)
    PATH.write_text(json.dumps(_data, indent=2), encoding="utf-8")
  except OSError:
    pass

def data_dir():
  d = _config_dir()
  d.mkdir(parents=True, exist_ok=True)
  return d