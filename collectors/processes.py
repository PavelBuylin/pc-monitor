import psutil

for proc in psutil.process_iter():
  proc.cpu_percent(interval=None)
      
def get_processes():
  processes = []

  for proc in psutil.process_iter(['name', 'pid', 'cpu_percent', 'status', 'memory_info']):
    processes.append({
      "name": proc.info["name"],
			"pid": proc.info["pid"],
      "cpu": f"{round(proc.info["cpu_percent"] / psutil.cpu_count())}%",
      "ram": proc.info["memory_info"].rss / (1024 ** 2),
      "status": proc.info["status"],
		})

  return processes