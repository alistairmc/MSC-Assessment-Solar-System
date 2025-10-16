"""UI helpers for drawing simple solar system shapes on a Tk canvas.
Comments and docstrings created with the help of AI (Cursor).
"""
# inspired by https://tkdocs.com/tutorial/canvas.html and https://www.pythonguis.com/tutorials/create-gui-tkinter/ and https://www.hashbangcode.com/article/using-events-tkinter-canvas-elements-python
from tkinter import Canvas

class SolarSystemUi(Canvas):
    """Thin wrapper around 'tkinter.Canvas' with convenience drawing helpers."""
    def add_canvas_title(self):
        self.create_text(516, 30, fill=self._default_color, font="Arial 25", text="Planets in our Solar System ", tags=("header"))
        
    def add_canvas_footer(self):
        self.create_text(516, 300, fill=self._default_color, font="Arial 12", text="Planets are displayed to scale; distances between Mars, Jupiter, Saturn, and Uranus have been condensed to fit the screen.", tags=("footer"))
    
    def __init__(self, solar_system, parent, **kwargs):
        """Initialize the canvas and default drawing styles.

        Args:
            parent (Widget): Parent Tk widget.
            **kwargs: Additional Canvas keyword options.
        """
        super().__init__(parent, **kwargs)
        self._solar_system = solar_system
        self._default_color = "#009900"
        self._default_fill_color = "#002200"
        self._default_line_width = 3
        self.add_canvas_title()
        self.add_canvas_footer()
    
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

    def add_planet(self, cx = 0, cy = 0, d = 0, title_text = "", color = None, bg_color = None, l_width = None):
        """Draw circle on the canvas.

        Args:
            cx (int | float): center x.
            cy (int | float): center y.
            d (int | float): diameter.
            color (str | None): Outline color; defaults to '_default_color'.
            bg_color (str | None): Fill color; defaults to '_default_fill_color'.
            l_width (int | float | None): Outline width; defaults to '_default_line_width'.
        """
        if d == 0:
            return
        if color is None:
            color = self._default_color
        if bg_color is None:
            bg_color = self._default_fill_color   
        if l_width is None:
            l_width = self._default_line_width
        
        x1 = cx - d / 2
        y1 = cy - d / 2
        x2 = cx + d / 2
        y2 = cy + d / 2
        title_x = cx
        title_y = cy + (d / 2) + 15
    
        self.create_oval(x1, y1, x2, y2, outline = color, fill = bg_color, width = l_width, tags=(title_text, "planet"))
        if title_text != "":
            self.create_text(title_x, title_y, fill=color, font="Arial 15", text=title_text.title(), tags=(title_text, "planet", "planet_label"))