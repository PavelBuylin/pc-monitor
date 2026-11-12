import psutil
import socket
import subprocess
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

def get_local_ip():
  s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
  try:
    s.connect(('8.8.8.8', 80))
    ip = s.getsockname()[0]
  except OSError:
    return None
  finally:
    s.close()
  return ip

def is_connected(name):
  cmd = f'(Get-NetAdapter -Name "{name}").MediaConnectionState'
  out = subprocess.check_output(
      ["powershell", "-Command", cmd], text=True,
      creationflags=subprocess.CREATE_NO_WINDOW).strip()
  return out == "Connected"

def get_adapter_kind(name):
  cmd = f'(Get-NetAdapter -Name "{name}").PhysicalMediaType'
  out = subprocess.check_output(
    ["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd],
    text=True, creationflags=subprocess.CREATE_NO_WINDOW
  ).strip()
  if "802.11" in out:
    return "Wi-Fi"
  if "802.3" in out:
    return "Ethernet"
  return "Other"

def get_active_adapter():
  ip = get_local_ip()
  if ip is None:
    return None, None
  for name, addrs in psutil.net_if_addrs().items():
    for a in addrs:
      if a.family == socket.AF_INET and a.address == ip:
        if is_connected(name):
          return get_adapter_kind(name), ip
        return None, ip
  return None, ip