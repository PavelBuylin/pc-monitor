import platform
import time

import psutil

IS_LINUX = platform.system() == "Linux"
_cache = {"time": 0.0, "value": None}

SENSORS = ("coretemp", "k10temp", "zenpower", "cpu_thermal", "cpu-thermal", "acpitz")
PREFERRED = ("package", "tctl", "tdie")

def _read():
  if not hasattr(psutil, "sensors_temperatures"):
    return None
  try:
    data = psutil.sensors_temperatures()
  except Exception:
    return None

  for key in SENSORS:
    entries = data.get(key)
    if not entries:
      continue
    for e in entries:
      if any(word in (e.label or "").lower() for word in PREFERRED):
        return e.current
    return max(e.current for e in entries)
  return None

def is_supported():
  return IS_LINUX


def get_cpu_temp():
  if not IS_LINUX:
    return None
  if time.time() - _cache["time"] < 0.5:
    return _cache["value"]
  _cache["value"], _cache["time"] = _read(), time.time()
  return _cache["value"]