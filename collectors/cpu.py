import cpuinfo

def get_cpu_name():
  fullname = cpuinfo.get_cpu_info()["brand_raw"]
  return fullname.replace("CPU @ ", "")