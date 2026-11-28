from collectors import settings_store

POINTS = 60

def apply_time_axis(ax, title_label, prefix):
  step = settings_store.interval_s()
  total = POINTS * step

  ax.set_xlim(0, POINTS - 1)
  positions = [i * (POINTS - 1) / 4 for i in range(5)]
  labels = [f"-{round(total * (4 - i) / 4)}s" if i < 4 else "now" for i in range(5)]
  ax.set_xticks(positions)
  ax.set_xticklabels(labels)

  title_label.configure(text=settings_store.window_title(prefix))