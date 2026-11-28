from collectors import settings_store

TEMP_UNITS = ("°C", "°F")
SPEED_UNITS = ("MB/s", "Mbit/s")

MIB_TO_MBIT = 1024 ** 2 * 8 / 10 ** 6

def temp_unit():
  value = settings_store.get("temp_unit")
  return value if value in TEMP_UNITS else "°C"

def speed_unit():
  value = settings_store.get("speed_unit")
  return value if value in SPEED_UNITS else "MB/s"

def temp(celsius):
  return celsius * 9 / 5 + 32 if temp_unit() == "°F" else celsius

def speed(mb_per_s):
  return mb_per_s * MIB_TO_MBIT if speed_unit() == "Mbit/s" else mb_per_s

def fmt_temp(celsius):
  return f"{temp(celsius):.0f} {temp_unit()}"

def fmt_speed(mb_per_s):
  return f"{speed(mb_per_s):.1f} {speed_unit()}"