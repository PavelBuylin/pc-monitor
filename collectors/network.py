import psutil
import socket
import subprocess
import platform
import time
import os
import re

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

# linux
def is_connected_linux(name):
  try:
    with open(f"/sys/class/net/{name}/carrier") as f:
      return f.read().strip() == "1"
  except OSError:
    return False

def get_adapter_kind_linux(name):
  base = f"/sys/class/net/{name}"
  if os.path.isdir(f"{base}/wireless"):
    return "Wi-Fi"
  if os.path.exists(f"{base}/device"):
    return "Ethernet"
  return "Other"

# macos
def _connections_macos(limit=50):
  try:
    out = subprocess.run(
      ["lsof", "-i", "-n", "-P"],
      capture_output=True, text=True, timeout=5
    ).stdout
  except (OSError, subprocess.SubprocessError):
    return None

  rows = []
  for line in out.splitlines()[1:]:
    parts = line.split()
    if len(parts) < 9:
      continue
    m = re.match(r"(\S+?)(?:->(\S+))?\s+\((\w+)\)", " ".join(parts[8:]))
    if not m:
      continue
    rows.append({
      "process": parts[0].replace("\\x20", " "),
      "local": m.group(1),
      "remote": m.group(2) or "-",
      "status": m.group(3),
    })

  rows.sort(key=lambda r: r["status"] != "ESTABLISHED")
  return rows[:limit]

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
  system = platform.system()

  if system == "Windows":
    return get_adapter_info_windows(name)

  if system == "Darwin":
    if not is_connected_macos(name):
      return None
    return get_adapter_kind_macos(name)

  if not is_connected_linux(name):
    return None
  return get_adapter_kind_linux(name)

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
    if platform.system() == "Darwin":
      return _connections_macos(limit)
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

# adapters
SYSTEM = platform.system()
_cache = {"time": 0.0, "kinds": {}}

def _kinds_windows():
  cmd = ("[Console]::OutputEncoding=[Text.Encoding]::UTF8; "
         "Get-NetAdapter | Where-Object {$_.HardwareInterface} | "
         "ForEach-Object { \"$($_.Name)|$($_.MediaConnectionState)|$($_.PhysicalMediaType)\" }")
  try:
    out = subprocess.check_output(
      ["powershell", "-NoProfile", "-NonInteractive", "-Command", cmd],
      text=True, encoding="utf-8", errors="ignore", timeout=5,
      creationflags=subprocess.CREATE_NO_WINDOW,
    )
  except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
    return {}

  result = {}
  for line in out.splitlines():
    parts = line.strip().split("|")
    if len(parts) != 3:
      continue
    name, state, media = parts
    if "802.11" in media or "Wireless LAN" in media:
      kind = "Wi-Fi"
    elif "802.3" in media:
      kind = "Ethernet"
    else:
      kind = "Other"
    result[name] = (kind, state == "Connected")
  return result

def _kinds_macos():
  try:
    out = subprocess.check_output(["networksetup", "-listallhardwareports"], text=True, timeout=5)
  except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError):
    return {}

  result, port = {}, ""
  for line in out.splitlines():
    if line.startswith("Hardware Port:"):
      port = line.split(":", 1)[1].strip()
    elif line.startswith("Device:"):
      dev = line.split(":", 1)[1].strip()
      if port == "Wi-Fi":
        kind = "Wi-Fi"
      elif "Ethernet" in port or "LAN" in port:
        kind = "Ethernet"
      else:
        continue

      connected = is_connected_macos(dev)
      if connected:
        result[dev] = (kind, connected)
  return result

def _kinds_linux():
  result = {}
  for name in psutil.net_if_addrs():
    base = f"/sys/class/net/{name}"
    if not os.path.exists(f"{base}/device"):
      continue
    wifi = os.path.exists(f"{base}/wireless")
    result[name] = ("Wi-Fi" if wifi else "Ethernet", None)
  return result

def _get_kinds():
  if time.time() - _cache["time"] > 10:
    fn = {"Windows": _kinds_windows, "Darwin": _kinds_macos}.get(SYSTEM, _kinds_linux)
    _cache["kinds"] = fn()
    _cache["time"] = time.time()
  return _cache["kinds"]

def _wifi_signal_dbm():
  if platform.system() != "Windows":
    return None
  try:
    out = subprocess.run(
      ["netsh", "wlan", "show", "interfaces"],
      capture_output=True, text=True, encoding="oem", errors="ignore",
      creationflags=subprocess.CREATE_NO_WINDOW, timeout=3,
    ).stdout
  except (OSError, subprocess.TimeoutExpired):
    return None
  m = re.search(r":\s*(\d+)%", out)
  if not m:
    return None
  return int(int(m.group(1)) / 2 - 100)

def get_adapters():
  kinds = _get_kinds()
  stats = psutil.net_if_stats()
  result = []
  for name, addrs in psutil.net_if_addrs().items():
    if name not in kinds or name not in stats:
      continue
    kind, connected = kinds[name]
    st = stats[name]
    up = st.isup if connected is None else connected
    if not up:
      continue
    mac = next((a.address for a in addrs if a.family == psutil.AF_LINK), "-")
    result.append({
        "name": name,
        "kind": kind,
        "up": up,
        "speed": st.speed,
        "mac": mac.replace("-", ":"),
        "signal": _wifi_signal_dbm() if kind == "Wi-Fi" and up else None,
    })

  if not result:
    result.append({
        "name": "Ethernet",
        "kind": "Ethernet",
        "up": False,
        "speed": 0,
        "mac": "-",
        "signal": None,
    })

  return result

_nic_last = {}
_session = {"sent": 0, "recv": 0}
_speed = {"time": time.time(), "sent": 0.0, "recv": 0.0}

def _physical_counters():
  counters = psutil.net_io_counters(pernic=True)
  kinds = _cache["kinds"]
  if kinds:
    return {n: c for n, c in counters.items() if n in kinds}
  return {n: c for n, c in counters.items() if "loopback" not in n.lower()}

def _sample():
  global _nic_last
  sent = recv = 0
  current = _physical_counters()
  for name, c in current.items():
    prev = _nic_last.get(name)
    if prev is None:
      continue
    ds = c.bytes_sent - prev.bytes_sent
    dr = c.bytes_recv - prev.bytes_recv
    sent += ds if ds >= 0 else c.bytes_sent
    recv += dr if dr >= 0 else c.bytes_recv
  _nic_last = current
  return sent, recv

def _update():
  now_time = time.time()
  elapsed = now_time - _speed["time"]
  if elapsed < 0.5:
    return
  ds, dr = _sample()
  _speed["sent"] = ds / elapsed / (1024 ** 2)
  _speed["recv"] = dr / elapsed / (1024 ** 2)
  _speed["time"] = now_time
  _session["sent"] += ds
  _session["recv"] += dr

def get_network_speed():
  _update()
  return {"sent": _speed["sent"], "recv": _speed["recv"]}

def get_session_totals():
  _update()
  return dict(_session)

_nic_last = _physical_counters()