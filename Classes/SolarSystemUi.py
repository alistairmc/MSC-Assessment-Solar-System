# inspired by https://tkdocs.com/tutorial/canvas.html
from tkinter import *

class SolarSystemUi(Canvas):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self._default_color = "#009900"
        self._default_fill_color = "#002200"
        self._default_line_width = 3
        
    def add_line(self, x1, y1, x2, y2, color = None, l_width = None):
        if color == None:
            color = self._default_color
        if l_width == None:
            l_width = self._default_line_width
        self.create_line(x1, y1, x2, y2, outline = color, width = l_width)

    def add_oval(self, x1, y1, x2, y2, color = None, bg_color = None, l_width = None):
        if color == None:
            color = self._default_color
        if bg_color == None:
            bg_color = self._default_fill_color   
        if l_width == None:
            l_width = self._default_line_width
        self.create_oval(x1, y1, x2, y2, outline = color, fill = bg_color, width = l_width)