import psutil

def get_ram_info():
  memory = psutil.virtual_memory()
  return {
		"total": round(memory.total / (1024 ** 3)),
		"used": round(memory.used / (1024 ** 3), 1),
		"percent": memory.percent
	}