import time
import pynvml

try:
  pynvml.nvmlInit()
  _handle = pynvml.nvmlDeviceGetHandleByIndex(0)
except Exception:
  _handle = None

_cache = {"time": 0.0, "data": None}

def _safe(fn, *args):
  try:
    return fn(*args)
  except Exception:
    return None

def _text(value):
  return value.decode() if isinstance(value, bytes) else value

def get_gpu_info():
  if _handle is None:
    return None

  if time.time() - _cache["time"] < 0.5:
    return _cache["data"]

  util = _safe(pynvml.nvmlDeviceGetUtilizationRates, _handle)
  memory = _safe(pynvml.nvmlDeviceGetMemoryInfo, _handle)
  temp = _safe(pynvml.nvmlDeviceGetTemperature, _handle, pynvml.NVML_TEMPERATURE_GPU)
  display = _safe(pynvml.nvmlDeviceGetDisplayActive, _handle)

  memory_used = int(memory.used) if memory else 0
  memory_total = int(memory.total) if memory else 0
  memory_free = int(memory.free) if memory else 0

  _cache["data"] = {
    "name": _text(_safe(pynvml.nvmlDeviceGetName, _handle)) or "NVIDIA GPU",
    "driver": _text(_safe(pynvml.nvmlSystemGetDriverVersion)) or "—",
    "load": float(util.gpu) if util else 0.0,
    "temperature": temp if temp is not None else 0,
    "memory_used": memory_used / (1024 ** 2),
    "memory_total": memory_total / (1024 ** 2),
    "memory_free": memory_free / (1024 ** 2),
    "display_active": bool(display),
  }
  _cache["time"] = time.time()
  return _cache["data"]

def get_gpu_extra():
  if _handle is None:
    return None

  power = _safe(pynvml.nvmlDeviceGetPowerUsage, _handle)
  limit = _safe(pynvml.nvmlDeviceGetPowerManagementLimit, _handle)
  return {
    "power": power / 1000 if power is not None else None,
    "power_limit": limit / 1000 if limit is not None else None,
    "core_clock": _safe(pynvml.nvmlDeviceGetClockInfo, _handle, pynvml.NVML_CLOCK_GRAPHICS),
    "memory_clock": _safe(pynvml.nvmlDeviceGetClockInfo, _handle, pynvml.NVML_CLOCK_MEM),
    "fan": _safe(pynvml.nvmlDeviceGetFanSpeed, _handle),
  }