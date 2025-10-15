"""UI helpers for drawing simple solar system shapes on a Tk canvas.
Comments and docstrings created with the help of AI (Cursor).
"""
# inspired by https://tkdocs.com/tutorial/canvas.html
from tkinter import Canvas

class SolarSystemUi(Canvas):
    """Thin wrapper around 'tkinter.Canvas' with convenience drawing helpers."""
    def __init__(self, parent, **kwargs):
        """Initialize the canvas and default drawing styles.

        Args:
            parent (Widget): Parent Tk widget.
            **kwargs: Additional Canvas keyword options.
        """
        super().__init__(parent, **kwargs)
        self._default_color = "#009900"
        self._default_fill_color = "#002200"
        self._default_line_width = 3
        
    def add_line(self, x1, y1, x2, y2, color = None, l_width = None):
        """Draw a line segment on the canvas.

        Args:
            x1 (int | float): Start x.
            y1 (int | float): Start y.
            x2 (int | float): End x.
            y2 (int | float): End y.
            color (str | None): Line color hex/name; defaults to '_default_color'.
            l_width (int | float | None): Line width; defaults to '_default_line_width'.
        """
        if color is None:
            color = self._default_color
        if l_width is None:
            l_width = self._default_line_width
        self.create_line(x1, y1, x2, y2, outline = color, width = l_width)

    def add_oval(self, x1, y1, x2, y2, color = None, bg_color = None, l_width = None):
        """Draw an oval (or circle) on the canvas.

        Args:
            x1 (int | float): Bounding box left.
            y1 (int | float): Bounding box top.
            x2 (int | float): Bounding box right.
            y2 (int | float): Bounding box bottom.
            color (str | None): Outline color; defaults to '_default_color'.
            bg_color (str | None): Fill color; defaults to '_default_fill_color'.
            l_width (int | float | None): Outline width; defaults to '_default_line_width'.
        """
        if color is None:
            color = self._default_color
        if bg_color is None:
            bg_color = self._default_fill_color   
        if l_width is None:
            l_width = self._default_line_width
        self.create_oval(x1, y1, x2, y2, outline = color, fill = bg_color, width = l_width)