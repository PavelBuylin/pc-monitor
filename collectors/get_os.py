import platform

def get_os():
  sys_name = platform.system()
  if sys_name == "Darwin":
    from macOS import macos_codenames

    ver_str = platform.mac_ver()[0] 
    if not ver_str:
        return "macOS (Unknown version)"

    major_ver = ver_str.split('.')[0]
    if major_ver == "10":
        major_ver = ".".join(ver_str.split('.')[:2])
    
    if major_ver in macos_codenames:
      os_line, codename = macos_codenames[major_ver]
      return f"{os_line} {codename} {ver_str}"
    else:
      return f"macOS {ver_str}"
  elif sys_name == "Linux":
     return f"Linux {platform.release()}"
  else:
    import wmi
    c = wmi.WMI()
    os_info = c.Win32_OperatingSystem()[0]

    return os_info.Caption.replace("Майкрософт", "Microsoft")