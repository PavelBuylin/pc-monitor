import wmi

def get_os():
  c = wmi.WMI()
  os_info = c.Win32_OperatingSystem()[0]
  
  return os_info.Caption.replace("Майкрософт", "Microsoft")

