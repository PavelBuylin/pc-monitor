import psutil
import time

_last = psutil.disk_io_counters()
_last_time = time.time()

def get_disk_speed():
  global _last, _last_time
  
  now = psutil.disk_io_counters()
  now_time = time.time()
  
  elapsed = now_time - _last_time
  
  if now and _last is not None :
    write = (now.write_bytes - _last.write_bytes) / elapsed / (1024 ** 2)
    read = (now.read_bytes - _last.read_bytes) / elapsed / (1024 ** 2)
  
  _last, _last_time = now, now_time
  
  return {
		"write": write,
		"read": read
  }