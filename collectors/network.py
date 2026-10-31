import psutil
import time

_last = psutil.net_io_counters()
_last_time = time.time()

def get_network_speed():
  global _last, _last_time
  
  now = psutil.net_io_counters()
  now_time = time.time()
  
  elapsed = now_time - _last_time
  
  sent = (now.bytes_sent - _last.bytes_sent) / elapsed / (1024 ** 2)
  recv = (now.bytes_recv - _last.bytes_recv) / elapsed / (1024 ** 2)
  
  _last, _last_time = now, now_time
  
  return {
		"sent": sent,
		"recv": recv
  }