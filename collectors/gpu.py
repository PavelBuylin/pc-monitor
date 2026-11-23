import time
import GPUtil
import pynvml

_cache = {"time": 0.0, "data": None}

def get_gpu_info():
  if time.time() - _cache["time"] < 0.5:
    return _cache["data"]

  try:
    gpus = GPUtil.getGPUs()
  except Exception:
    gpus = []

  data = None
  if gpus:
    gpu = gpus[0]
    data = {
      "name": gpu.name,
      "driver": gpu.driver,
      "load": gpu.load * 100,
      "temperature": gpu.temperature,
      "memory_used": gpu.memoryUsed,
      "memory_total": gpu.memoryTotal,
      "memory_free": gpu.memoryFree,
    }

  _cache["data"] = data
  _cache["time"] = time.time()
  return data

try:
  pynvml.nvmlInit()
  _handle = pynvml.nvmlDeviceGetHandleByIndex(0)
except Exception:
  _handle = None


def _safe(fn, *args):
  try:
    return fn(*args)
  except Exception:
    return None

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