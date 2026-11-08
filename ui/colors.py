import customtkinter as CTk

BG = ("#f2f2f2", "#1a1a1a")
SIDEBAR_BG = ("#e0e0e0", "#303030")
ACTIVE = "#1f6aa5"
HOVERING = ("#d0d0d0", "#454545")
FRAME_BG = ("#e4e4e4", "#2b2b2b")

TEXT = ("#1a1a1a", "white")
DEFAULT_TEXT = ("#5c5c5c", "#a3a3a3")

GRID = ("#d0d0d0", "#3d3d3d")

TABLE_TEXT = ("#1a1a1a", "#e6e6e6")
TABLE_HEADING = ("#555555", "#a3a3a3")
TABLE_SELECTED = ("#b8d4f0", "#243b55")

def pick_color(color):
  return color[1] if CTk.get_appearance_mode() == "Dark" else color[0]