import sqlite3
import time
from contextlib import closing
from datetime import datetime
from pathlib import Path

from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.figure import Figure
from matplotlib.dates import date2num, DateFormatter

from collectors.cpu import get_cpu_usage
from collectors.memory import get_ram_info
from collectors.storage import get_disk_info
from collectors import settings_store

DB_PATH = Path(__file__).resolve().parent.parent / "history.db"
PERIODS = {"hour": 3600, "day": 86400, "week": 604800}
METRICS = ("cpu", "ram", "disk")
NAMES = {"cpu": "CPU", "ram": "RAM", "disk": "Disk"}
THRESHOLDS = {"cpu": 90, "ram": 80, "disk": 70}
RECORDS_LIMIT = 200
ALERTS_LIMIT = 3

_last_purge = 0.0
_active = set()

def _connect():
  conn = sqlite3.connect(DB_PATH, timeout=5)
  conn.execute("PRAGMA journal_mode=WAL")
  return conn

def init_db():
  with closing(_connect()) as conn, conn:
    conn.execute("CREATE TABLE IF NOT EXISTS samples "
                 "(ts INTEGER PRIMARY KEY, cpu REAL, ram REAL, disk REAL)")
    conn.execute("CREATE TABLE IF NOT EXISTS alerts "
                 "(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER, text TEXT)")

  purge()
  conn = _connect()
  try:
    conn.execute("VACUUM")
  finally:
    conn.close()

def record_sample():
  global _last_purge
  values = {
    "cpu": get_cpu_usage(),
    "ram": get_ram_info()["percent"],
    "disk": get_disk_info()["percent"],
  }
  now = int(time.time())

  with closing(_connect()) as conn, conn:
    conn.execute("INSERT OR REPLACE INTO samples VALUES (?, ?, ?, ?)", (now, values["cpu"], values["ram"], values["disk"]))

    for key, limit in THRESHOLDS.items():
      value = values[key]
      if value > limit:
        if key not in _active:
          _active.add(key)
          conn.execute("INSERT INTO alerts (ts, text) VALUES (?, ?)", (now, f"{NAMES[key]} {value:.0f}% > {limit}%"))
      else:
        _active.discard(key)

  if time.time() - _last_purge > 3600:
    _last_purge = time.time()
    purge()

def format_time(ts, seconds=False):
  dt = datetime.fromtimestamp(ts)
  fmt = "%H:%M:%S" if seconds else "%H:%M"
  if dt.date() != datetime.now().date():
    fmt = "%d.%m " + fmt
  return dt.strftime(fmt)

def get_history(period):
  span = PERIODS[period]
  since = int(time.time()) - span
  bucket = max(10, span // 120)

  with closing(_connect()) as conn:
    count, first = conn.execute("SELECT COUNT(*), MIN(ts) FROM samples").fetchone()

    rows = conn.execute(
      "SELECT (ts / ?) * ?, AVG(cpu), AVG(ram), AVG(disk) "
      "FROM samples WHERE ts >= ? GROUP BY 1 ORDER BY 1",
      (bucket, bucket, since)).fetchall()

    s = conn.execute(
      "SELECT MIN(cpu), MAX(cpu), AVG(cpu), MIN(ram), MAX(ram), AVG(ram), "
      "MIN(disk), MAX(disk), AVG(disk) FROM samples WHERE ts >= ?", (since,)).fetchone()

    peak = conn.execute(
      "SELECT ts, cpu FROM samples WHERE ts >= ? ORDER BY cpu DESC LIMIT 1", (since,)).fetchone()

    records = conn.execute(
      "SELECT ts, cpu, ram, disk FROM samples ORDER BY ts DESC LIMIT ?", (RECORDS_LIMIT,)).fetchall()

    alerts = conn.execute(
      "SELECT ts, text FROM alerts ORDER BY ts DESC LIMIT ?", (ALERTS_LIMIT,)).fetchall()

  return {
    "count": count,
    "since": first,
    "points": {
      "ts": [r[0] for r in rows],
      "cpu": [r[1] for r in rows],
      "ram": [r[2] for r in rows],
      "disk": [r[3] for r in rows],
    },
    "stats": {"cpu": s[0:3], "ram": s[3:6], "disk": s[6:9]},
    "peak": peak,
    "records": records,
    "alerts": alerts,
  }

def export_pdf(path, period):
  data = get_history(period)
  pts = data["points"]
  colors = {"cpu": "#3b9ae1", "ram": "#3fb950", "disk": "#f0a030"}

  fig = Figure(figsize=(8.27, 11.69))
  fig.text(0.08, 0.95, f"PC Monitor: history ({period})", fontsize=16, weight="bold")
  fig.text(0.08, 0.925, "Generated " + datetime.now().strftime("%d.%m.%Y %H:%M"), fontsize=9, color="gray")

  ax = fig.add_axes((0.08, 0.58, 0.84, 0.31))
  times = [date2num(datetime.fromtimestamp(t)) for t in pts["ts"]]
  for key in METRICS:
    ax.plot(times, pts[key], color=colors[key], linewidth=1.8, label=NAMES[key])
  
  ax.xaxis_date()
  ax.xaxis.set_major_formatter(DateFormatter("%d.%m %H:%M"))
  ax.set_ylim(0, 100)
  ax.grid(axis="y", alpha=0.3)
  ax.legend(loc="upper right", frameon=False)
  fig.autofmt_xdate()

  y = 0.48
  for x, title in ((0.30, "Min"), (0.45, "Max"), (0.60, "Avg")):
    fig.text(x, y, title, fontsize=10, color="gray")
  for key in METRICS:
    y -= 0.03
    fig.text(0.08, y, NAMES[key], fontsize=11)
    for x, value in zip((0.30, 0.45, 0.60), data["stats"][key]):
      fig.text(x, y, "-" if value is None else f"{value:.0f}%", fontsize=11, weight="bold")

  with PdfPages(path) as pdf:
    pdf.savefig(fig)

def keep_days():
  value = settings_store.get("history_keep")
  return value if value in (7, 30, 90) else 30

def purge():
  old = int(time.time()) - keep_days() * 86400
  with closing(_connect()) as conn, conn:
    conn.execute("DELETE FROM samples WHERE ts < ?", (old,))
    conn.execute("DELETE FROM alerts WHERE ts < ?", (old,))

def db_size():
  total = 0
  for suffix in ("", "-wal", "-shm"):
    try:
      total += Path(str(DB_PATH) + suffix).stat().st_size
    except OSError:
      pass
  return total

def format_size(n):
  for unit in ("B", "KB", "MB"):
    if n < 1024:
      return f"{n:.0f} {unit}" if unit == "B" else f"{n:.1f} {unit}"
    n /= 1024
  return f"{n:.1f} GB"

def clear_history():
  _active.clear()
  conn = _connect()
  try:
    conn.execute("DELETE FROM samples")
    conn.execute("DELETE FROM alerts")
    conn.commit()
    conn.execute("VACUUM")
    conn.execute("PRAGMA wal_checkpoint(TRUNCATE)")
  finally:
    conn.close()