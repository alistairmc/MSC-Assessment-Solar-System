"""UI helpers for drawing simple solar system shapes on a Tk canvas.
Comments and docstrings created with the help of AI (Cursor).
"""
# inspired by:
# https://tkdocs.com/tutorial/canvas.html
# https://www.pythonguis.com/tutorials/create-gui-tkinter/
# https://www.hashbangcode.com/article/using-events-tkinter-canvas-elements-python
import sys
import tkinter as tk
from Classes.Constants import QueryStatus, GUIConstants

class SolarSystemGui(tk.Tk):
    """Thin wrapper around 'tkinter.Canvas' with convenience drawing helpers.""" 
    def __init__(self, solar_system, query_parser):
        """Initialize the canvas and default drawing styles.

        Args:
            solar_system (SolarSystem): The solar system data container.
            query_parser (QueryParser): The query parser for handling user input.
        """
        super().__init__()
        self.ui_width = GUIConstants.WINDOW_WIDTH
        self.ui_height = GUIConstants.WINDOW_HEIGHT
        self.ui_title = GUIConstants.WINDOW_TITLE
        self.ui_bg_color = GUIConstants.BACKGROUND_COLOR
        self.solar_system_ui_height = self.ui_height
        self.solar_system = solar_system
        self.query_parser = query_parser
        self._default_light_color = GUIConstants.LIGHT_COLOR
        self._default_light_fill_color = GUIConstants.LIGHT_FILL_COLOR
        self._default_color = GUIConstants.DEFAULT_COLOR
        self._default_fill_color = GUIConstants.DEFAULT_FILL_COLOR
        self._default_dark_color = GUIConstants.DARK_COLOR
        self._default_dark_fill_color = GUIConstants.DARK_FILL_COLOR
        self._default_line_width = GUIConstants.DEFAULT_LINE_WIDTH
        self._user_text_input_value = tk.StringVar()
        self._planets_gfx = []
        self._dwarf_planets_gfx = []

        # Setup window.
        self.title(self.ui_title)
        self.geometry(f"{self.ui_width}x{self.ui_height}+0+0")
        self.resizable(False, False)
        
        # Fixed size 12x12 grid config.
        # https://www.reddit.com/r/learnpython/comments/1aye2oz/tkinter_grid_layout_and_rowcolumn_configuring/
        self.columnconfigure(1, weight=1, minsize=self.ui_width)
        self.rowconfigure(1, weight=1, minsize=self.ui_height)
        
        # Setup Canvas.
        self.canvas = tk.Canvas(self, width = self.ui_width, height = self.ui_height)
        self.canvas.grid(column=0, row=0, columnspan=1, rowspan=1)
        self.canvas.config(bg = self.ui_bg_color)
        
        # Add Graphics to the canvas.
        self.add_solar_system_panel()
        self.add_dwarf_planet_panel()
        self.add_query_input_panel()
        self.add_query_display_panel()
        self.bind_all_events()
        self.add_footer()
        
    def add_planet(self, cx=0, cy=0, d=0, title_text="", color=None, bg_color=None, l_width=None):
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
    
        tmp_planet = self.canvas.create_oval(
            x1, y1, x2, y2, outline=color, fill=bg_color, width=l_width,
            tags=("click_target", title_text))
        tmp_planet_label = self.canvas.create_text(
            title_x, title_y, fill=color, font="Arial 15",
            text=title_text.title(), tags=("click_target", title_text))
        planet_item = {
            "name": title_text,
            "planet": tmp_planet, 
            "label": tmp_planet_label
            }
        
        return planet_item
    
    def add_dwarf_planet(self, dwarf_planet_name, dwarf_planet_x, dwarf_planet_y):
        """Add a dwarf planet label to the canvas.
        
        Args:
            dwarf_planet_name (str): Name of the dwarf planet.
            dwarf_planet_x (int): X coordinate for the label.
            dwarf_planet_y (int): Y coordinate for the label.
            
        Returns:
            dict: Dictionary containing the dwarf planet name and label reference.
        """
        tmp_dwarf_planet_label = self.canvas.create_text(
            dwarf_planet_x, dwarf_planet_y, width=200, fill=self._default_color,
            anchor=tk.W, font="Arial 18", text=dwarf_planet_name.title(),
            tags=("click_target", dwarf_planet_name.title()))
        dwarf_planet_item = {
            "name": dwarf_planet_name,
            "label": tmp_dwarf_planet_label
            }
        return dwarf_planet_item

    def add_solar_system_panel(self):
        """Render the main solar system panel with planets."""
        self.canvas.create_rectangle(
            25, 25, 1025, 235, outline=self._default_dark_color,
            fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(
            50, 60, fill=self._default_dark_color, anchor=tk.W, font="Arial 23",
            text="Planets in our Solar System ")
        for planet in self.solar_system.planets:
            self._planets_gfx.append(self.add_planet(
                planet.get_relative_planet_canvas_x(), 120,
                planet.get_relative_planet_canvas_diameter(), planet.name))

    def bind_all_events(self):
        """Bind all events to clickable objects for user interaction."""
        for planet in self._planets_gfx:
            self.canvas.tag_bind(planet["planet"], '<Button-1>', self.object_clicked_handler)
            self.canvas.tag_bind(planet["label"], '<Button-1>', self.object_clicked_handler)
            self.canvas.tag_bind(planet["planet"], '<Enter>', self.on_hover_enter_handler)
            self.canvas.tag_bind(planet["label"], '<Enter>', self.on_hover_enter_handler)
            self.canvas.tag_bind(planet["planet"], '<Leave>', self.on_hover_leave_handler)
            self.canvas.tag_bind(planet["label"], '<Leave>', self.on_hover_leave_handler)
        for dwarf_planet in self._dwarf_planets_gfx:
            self.canvas.tag_bind(dwarf_planet["label"], '<Button-1>', self.object_clicked_handler)
            self.canvas.tag_bind(dwarf_planet["label"], '<Enter>', self.on_hover_enter_handler)
            self.canvas.tag_bind(dwarf_planet["label"], '<Leave>', self.on_hover_leave_handler)

    def set_active_planet_gfx(self, planet_name=""):
        """Set active planet icon and reset others.
        
        Args:
            planet_name (str): Name of the planet to highlight.
        """
        for planet in self._planets_gfx:
            if planet["name"] == planet_name:
                self.canvas.itemconfigure(planet["planet"], fill = self._default_light_fill_color, outline = self._default_light_color)
                self.canvas.itemconfigure(planet["label"], fill = self._default_light_color)
            else:
                self.canvas.itemconfigure(planet["planet"], fill = self._default_fill_color, outline = self._default_color)
                self.canvas.itemconfigure(planet["label"], fill = self._default_color)
    
    def set_active_dwarf_planet_gfx(self, dwarf_planet_name=""):
        """Set active dwarf planet icon and reset others.
        
        Args:
            dwarf_planet_name (str): Name of the dwarf planet to highlight.
        """
        for dwarf_planet in self._dwarf_planets_gfx:
            if dwarf_planet["name"] == dwarf_planet_name:
                self.canvas.itemconfigure(dwarf_planet["label"], fill = self._default_light_color)
            else:
                self.canvas.itemconfigure(dwarf_planet["label"], fill = self._default_color)
                
    def add_footer(self):
        """Render the footer panel with scale information."""
        self.canvas.create_rectangle(
            25, 700, 1025, 750, outline=self._default_dark_color,
            fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(
            516, 725, fill=self._default_dark_color, font="Arial 12",
            text="Planets are displayed to scale; distances between Mars, Jupiter, "
                 "Saturn, and Uranus have been condensed to fit the screen.")
    
    def add_query_input_panel(self):
        """Render the query input panel with text field and search button."""
        self.canvas.create_rectangle(305, 260, 1025, 320, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(325, 290, fill=self._default_dark_color, anchor=tk.W, font="Arial 18", text="Type a query:")
        # Add User form entry field.
        self._query_input = tk.Entry(self, bg="black", highlightbackground = self._default_dark_color, highlightcolor = self._default_color, foreground=self._default_color, textvariable = self._user_text_input_value, font = ("Arial", 18))
        self._query_input.place(x=440, y=274, width=460)
        # Add query submit button ( Wanted to style this but there is a bug for Mac so just leaving stock).
        self._query_button = tk.Button( text="Search", font = ("Arial", 18), command=self.query_handler, cursor="hand2" )
        self._query_button.place(x=910, y=274)
        # Bind the enter key
        self.bind('<Return>', self.enter_key_handler)
    
    def add_query_display_panel(self):
        """Render the query display panel for showing results."""
        self.canvas.create_rectangle(305, 345, 1025, 675, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(325, 360, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Query result:")
        self.canvas_query_result_text = self.canvas.create_text(415, 363, width=585, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")
        self.canvas.create_text(325, 470, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Name:")
        self.canvas_planet_name_text = self.canvas.create_text(375, 473, width=100, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")
        self.canvas.create_text(475, 470, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Type:")
        self.canvas_planet_type_text = self.canvas.create_text(520, 473, width=90, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")
        self.canvas.create_text(610, 470, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Mass:")
        self.canvas_planet_mass_text = self.canvas.create_text(660, 473, width=100, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")
        self.canvas.create_text(775, 470, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Distance from sun:")
        self.canvas_planet_sun_text = self.canvas.create_text(910, 473, width=100, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")
        self.canvas.create_text(325, 505, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Description:")
        self.canvas_planet_description_text = self.canvas.create_text(410, 508, width=600, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")   
        self.canvas.create_text(325, 570, fill=self._default_dark_color, anchor=tk.NW, font="Arial 15", text="Moons:")
        self.canvas_planet_moons_text = self.canvas.create_text(385, 573, width=625, fill=self._default_color, anchor=tk.NW, font="Arial 12", text="")

    def add_dwarf_planet_panel(self):
        """Render the dwarf planet panel with clickable labels."""
        self.canvas.create_rectangle(25, 260, 280, 675, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width, tags=("dwarf_planet_panel", "dwarf_planet_panelbackground"))
        self.canvas.create_text(50, 302, width=200, fill=self._default_dark_color, anchor=tk.W, font="Arial 18", text="Dwarf Planets in our Solar System", tags=("dwarf_planet_panel", "dwarf_planet_panel_header", "dwarf_planet_panel_title"))
        self.canvas.create_line(50, 345, 250, 345, fill=self._default_dark_color, width=self._default_line_width, tags=("dwarf_planet_panel", "dwarf_planet_panel_header", "dwarf_planet_panel_header_hr"))
        dwarf_planet_x = 50
        dwarf_planet_y = 375
        for dwarf_planet in self.solar_system.dwarf_planets:
            self._dwarf_planets_gfx.append(self.add_dwarf_planet(dwarf_planet.name, dwarf_planet_x, dwarf_planet_y))
            dwarf_planet_y += 35

    def update_query_display_panel(self, search_result):
        """Update the display panel with query results.
        
        Args:
            search_result (dict): Query result dictionary with status and message.
        """
        if search_result["q_status"] == QueryStatus.EXIT:
            sys.exit(1)
        elif search_result["q_status"] == QueryStatus.RESULT:
            self.canvas.itemconfigure(self.canvas_query_result_text, text=self.query_parser.get_query_result().query_result)
        elif search_result["q_status"] == QueryStatus.NO_RESULT or search_result["q_status"] == QueryStatus.HELP:
            self.canvas.itemconfigure(self.canvas_query_result_text, text=search_result["msg"])

        # Clear or set planet info
        self.set_active_planet_gfx(self.query_parser.get_query_result().name)
        self.set_active_dwarf_planet_gfx(self.query_parser.get_query_result().name)
        self.canvas.itemconfigure(self.canvas_planet_name_text, text=self.query_parser.get_query_result().name)
        self.canvas.itemconfigure(self.canvas_planet_type_text, text=self.query_parser.get_query_result().ptyp)
        self.canvas.itemconfigure(self.canvas_planet_mass_text, text=self.query_parser.get_query_result().mass)
        self.canvas.itemconfigure(self.canvas_planet_sun_text, text=self.query_parser.get_query_result().distance_from_sun)
        self.canvas.itemconfigure(self.canvas_planet_description_text, text=self.query_parser.get_query_result().description)
        self.canvas.itemconfigure(self.canvas_planet_moons_text, text=self.query_parser.get_query_result().moons)
        
    def query_handler(self, _event=None):
        """Handle query submission and update the display.
        
        Args:
            _event: Optional event parameter (unused but kept for consistency).
        """
        self.query_parser.set_query(self._user_text_input_value.get())
        self.query_parser.parse_query()
        search_result = self.query_parser.process_query()
        self.update_query_display_panel(search_result)
    
    def enter_key_handler(self, _event):
        """Handle Enter key press for query submission.
        
        Args:
            _event: Tkinter event object (unused).
        """
        self.query_handler()

    def on_hover_enter_handler(self, _event):
        """Handle hover enter event for clickable objects."""
        self.canvas.config(cursor="hand2")

    def on_hover_leave_handler(self, _event):
        """Handle hover leave event for clickable objects."""
        self.canvas.config(cursor="")

    def object_clicked_handler(self, _event):
        """Handle clicks on planets or dwarf planets.
        
        Args:
            _event: Tkinter event object containing click coordinates.
        """
        clicked_item = self.canvas.find_closest(_event.x, _event.y)
        clicked_tags = self.canvas.gettags(clicked_item)
        clicked_planet = list(set(clicked_tags) & set(self.query_parser.get_solar_system().get_list_of_planet_names()))
        clicked_dwarf_planet = list(set(clicked_tags) & set(self.query_parser.get_solar_system().get_list_of_dwarf_planet_names()))

        if clicked_planet:
            self._user_text_input_value.set(clicked_planet[0])
            self.query_handler()
        elif clicked_dwarf_planet:
            self._user_text_input_value.set(clicked_dwarf_planet[0])
            self.query_handler()
        
        