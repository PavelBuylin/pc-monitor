import cpuinfo
import psutil
import time

def get_cpu_name():
  fullname = cpuinfo.get_cpu_info()["brand_raw"]
  return fullname.replace("CPU @ ", "")

psutil.cpu_percent(interval=None)

_last_value = 0.0
_last_time = 0.0

def get_cpu_usage():
  global _last_value, _last_time
  
  now = time.time()
  if now - _last_time >= 0.5:
    _last_value = psutil.cpu_percent(interval=None)
    _last_time = now


  return _last_value