import platform
import psutil

def get_disk_info():
    sys_name = platform.system()

    if sys_name in ["Darwin", "Linux"]:
        root = "/" if sys_name == "Linux" else "/System/Volumes/Data"
        
        disk_info = psutil.disk_usage(root)
    else:
        disk_info = psutil.disk_usage("C:")
            
    return {
        "total": round(disk_info.total / (1024 ** 3)),
        "used": round(disk_info.used / (1024 ** 3), 1),
        "percent": disk_info.percent
    }