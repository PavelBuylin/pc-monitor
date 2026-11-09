import psutil

CPU_COUNT = psutil.cpu_count() or 1

for proc in psutil.process_iter():
  try:
      proc.cpu_percent(interval=None)
  except (psutil.NoSuchProcess, psutil.AccessDenied):
      continue
      
def get_processes():
  processes = []

  for proc in psutil.process_iter(['name', 'pid', 'cpu_percent', 'status', 'memory_info']):
    try:
      if proc.pid == 0:
        continue
      if proc.info['cpu_percent'] is None or proc.info['memory_info'] is None:
        continue
      processes.append({
        "name": proc.info["name"],
        "pid": proc.info["pid"],
        "cpu": round(proc.info["cpu_percent"] / CPU_COUNT),
        "ram": round(proc.info["memory_info"].rss / (1024 ** 2), 2),
        "status": proc.info["status"],
      })

    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
      continue

  return processes