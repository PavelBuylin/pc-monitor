import psutil

def get_disk_info():
  disk_info = psutil.disk_usage("C:")
  return {
		"total": round(disk_info.total / (1024 ** 3)),
		"used": round(disk_info.used / (1024 ** 3), 1),
		"percent": disk_info.percent
	}