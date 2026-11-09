import multiprocessing as mp

def worker(data_queue, refresh_event, interval):
  from collectors.processes import get_processes

  while True:
    data = get_processes()

    if data_queue.full():
      try:
        data_queue.get_nowait()
      except Exception:
        pass
    data_queue.put(data)

    refresh_event.wait(interval)
    refresh_event.clear()

def start_worker(interval=2):
  data_queue = mp.Queue(maxsize=1)
  refresh_event = mp.Event()
  mp.Process(target=worker, args=(data_queue, refresh_event, interval), daemon=True).start()
  return data_queue, refresh_event