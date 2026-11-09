import GPUtil
  
def get_gpu_info():
  gpus = GPUtil.getGPUs()
      
  info = {}
  for gpu in gpus:
      info["load"] = gpu.load * 100
      info["temperature"] = gpu.temperature
  return info