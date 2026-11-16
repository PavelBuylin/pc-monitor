import psutil
import socket
import subprocess
import platform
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

_start = psutil.net_io_counters()

def get_session_totals():
  now = psutil.net_io_counters()
  return {
    "sent": max(0, now.bytes_sent - _start.bytes_sent),
    "recv": max(0, now.bytes_recv - _start.bytes_recv),
  }

def format_bytes(n):
  for unit in ("B", "KB", "MB", "GB"):
    if n < 1024:
      return f"{n:.1f} {unit}"
    n /= 1024
  return f"{n:.1f} TB"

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

# windows
def get_adapter_info_windows(name):
  cmd = (f'$a = Get-NetAdapter -Name "{name}"; '
         f'"$($a.MediaConnectionState)|$($a.PhysicalMediaType)|$($a.HardwareInterface)"')
  try:
    out = subprocess.check_output(
      ["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd],
      text=True, creationflags=subprocess.CREATE_NO_WINDOW
    ).strip()
  except (subprocess.CalledProcessError, FileNotFoundError, OSError):
    return None

  parts = (out.split("|") + ["", "", ""])[:3]
  state, media, hardware = parts

  if state != "Connected" or hardware != "True":
    return None
  if "802.11" in media:
    return "Wi-Fi"
  if "802.3" in media:
    return "Ethernet"
  return "Other"

# macos
def get_adapter_kind_macos(name):
  try:
    out = subprocess.check_output(["networksetup", "-listallhardwareports"], text=True)
  except (subprocess.CalledProcessError, FileNotFoundError, OSError):
    return "Other"

  port = ""
  for line in out.splitlines():
    if line.startswith("Hardware Port:"):
      port = line.split(":", 1)[1].strip()
    elif line.startswith("Device:") and line.split(":", 1)[1].strip() == name:
      if port == "Wi-Fi":
        return "Wi-Fi"
      if "Ethernet" in port or "LAN" in port:
        return "Ethernet"
      return "Other"
  return "Other"

def is_connected_macos(name):
  try:
    out = subprocess.check_output(["ifconfig", name], text=True)
  except (subprocess.CalledProcessError, FileNotFoundError, OSError):
    return False
  return "status: active" in out

def get_adapter_info(name):
  if platform.system() == "Windows":
    return get_adapter_info_windows(name)
  if platform.system() == "Darwin":
    if not is_connected_macos(name):
      return None
    return get_adapter_kind_macos(name)

def get_active_adapter():
  ip = get_local_ip()
  if ip is None:
    return None, None

  for name, addrs in psutil.net_if_addrs().items():
    for a in addrs:
      if a.family == socket.AF_INET and a.address == ip:
        return get_adapter_info(name), ip

  return None, ip

def format_addr(addr):
  if not addr:
    return "-"
  ip, port = addr
  return f"{ip}:{port}"

def get_connections(limit=50):
  rows = []
  try:
    conns = psutil.net_connections(kind="inet")
  except psutil.AccessDenied:
    return None

  names = {}
  for c in conns:
    if not c.raddr and c.status != psutil.CONN_LISTEN:
      continue

    if c.pid not in names:
      try:
        names[c.pid] = psutil.Process(c.pid).name() if c.pid else "-"
      except (psutil.NoSuchProcess, psutil.AccessDenied):
        names[c.pid] = "-"

    rows.append({
      "process": names[c.pid],
      "local": format_addr(c.laddr),
      "remote": format_addr(c.raddr),
      "status": c.status,
    })

  rows.sort(key=lambda r: r["status"] != "ESTABLISHED")
  return rows[:limit]