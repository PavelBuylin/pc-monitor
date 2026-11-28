import multiprocessing as mp
from collectors import settings_store

def worker(data_queue, refresh_event):
  from collectors.processes import get_processes

  while True:
    data = get_processes()

    if data_queue.full():
      try:
        data_queue.get_nowait()
      except Exception:
        pass
    data_queue.put(data)

    refresh_event.wait(settings_store.read_refresh_from_disk())
    refresh_event.clear()

def start_worker():
  data_queue = mp.Queue(maxsize=1)
  refresh_event = mp.Event()
  mp.Process(target=worker, args=(data_queue, refresh_event), daemon=True).start()
  return data_queue, refresh_event