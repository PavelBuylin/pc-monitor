def update_bar(bar, percent):
	bar.set(percent / 100)
	if percent >= 90:
		color = "#e5484d"
	elif percent >= 70:
		color = "#f0a030"
	elif percent >= 35:
		color = "#3b9ae1"
	else: color = "#3fb950"
      
	bar.configure(progress_color=color)