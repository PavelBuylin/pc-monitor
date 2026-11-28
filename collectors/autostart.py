import platform
import plistlib
import sys
from pathlib import Path

SYSTEM = platform.system()
APP_NAME = "PCMonitor"
MAIN = Path(__file__).resolve().parent.parent / "main.py"

def _command_list():
  if getattr(sys, "frozen", False):
    return [sys.executable]
  exe = Path(sys.executable)
  if SYSTEM == "Windows" and exe.with_name("pythonw.exe").exists():
    exe = exe.with_name("pythonw.exe")
  return [str(exe), str(MAIN)]

# Windows
RUN_KEY = r"Software\Microsoft\Windows\CurrentVersion\Run"

def _win_enabled():
  import winreg
  try:
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY) as key:
      winreg.QueryValueEx(key, APP_NAME)
      return True
  except OSError:
    return False

def _win_set(enabled):
  import winreg
  with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_KEY, 0, winreg.KEY_SET_VALUE) as key:
    if enabled:
      cmd = " ".join(f'"{part}"' for part in _command_list())
      winreg.SetValueEx(key, APP_NAME, 0, winreg.REG_SZ, cmd)
    else:
      try:
        winreg.DeleteValue(key, APP_NAME)
      except FileNotFoundError:
        pass

# macOS
PLIST = Path.home() / "Library" / "LaunchAgents" / f"com.{APP_NAME.lower()}.plist"

def _mac_enabled():
  return PLIST.exists()

def _mac_set(enabled):
  if enabled:
    PLIST.parent.mkdir(parents=True, exist_ok=True)
    with open(PLIST, "wb") as f:
      plistlib.dump({"Label": f"com.{APP_NAME.lower()}",
                     "ProgramArguments": _command_list(),
                     "RunAtLoad": True}, f)
  else:
    PLIST.unlink(missing_ok=True)

# Linux
DESKTOP = Path.home() / ".config" / "autostart" / f"{APP_NAME}.desktop"

def _linux_enabled():
  return DESKTOP.exists()

def _linux_set(enabled):
  if enabled:
    DESKTOP.parent.mkdir(parents=True, exist_ok=True)
    cmd = " ".join(f'"{part}"' for part in _command_list())
    DESKTOP.write_text(f"[Desktop Entry]\nType=Application\nName=PC Monitor\nExec={cmd}\n")
  else:
    DESKTOP.unlink(missing_ok=True)

def is_enabled():
  if SYSTEM == "Windows":
    return _win_enabled()
  if SYSTEM == "Darwin":
    return _mac_enabled()
  return _linux_enabled()

def set_enabled(enabled):
  if SYSTEM == "Windows":
    _win_set(enabled)
  elif SYSTEM == "Darwin":
    _mac_set(enabled)
  else:
    _linux_set(enabled)