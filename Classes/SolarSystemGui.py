"""UI helpers for drawing simple solar system shapes on a Tk canvas.
Comments and docstrings created with the help of AI (Cursor).
"""
# inspired by https://tkdocs.com/tutorial/canvas.html and https://www.pythonguis.com/tutorials/create-gui-tkinter/ and https://www.hashbangcode.com/article/using-events-tkinter-canvas-elements-python
import sys
import tkinter as tk

class SolarSystemGui(tk.Tk):
    """Thin wrapper around 'tkinter.Canvas' with convenience drawing helpers.""" 
    def __init__(self, solar_system, query_parser):
        """Initialize the canvas and default drawing styles.

        Args:
            solar_system (class): the solar system.
        """
        super().__init__()
        self.ui_width = 1050
        self.ui_height = 768
        self.ui_title = "Solar System Information"
        self.ui_bg_color = "black"
        self.solar_system_ui_height = self.ui_height
        self.solar_system = solar_system
        self.query_parser = query_parser
        self._default_light_color = "#01EE01"
        self._default_light_fill_color = "#004400"
        self._default_color = "#009900"
        self._default_fill_color = "#002200"
        self._default_dark_color = "#004900"
        self._default_dark_fill_color = "#001100"
        self._default_line_width = 3
        self._user_text_input_value = tk.StringVar()

        # Setup window.
        self.title(self.ui_title)
        self.geometry(f"{self.ui_width}x{self.ui_height}+0+0")
        self.resizable(False, False)
        
        # Fixed size 12x12 grid config.
        self.columnconfigure(1, weight=1, minsize=self.ui_width) # https://www.reddit.com/r/learnpython/comments/1aye2oz/tkinter_grid_layout_and_rowcolumn_configuring/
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
        self.add_footer()
        
    def add_planet(self, cx = 0, cy = 0, d = 0, title_text = "", color = None, bg_color = None, l_width = None):
        """Draw circle on the canvas.

        Args:
            cx (int | float): center x.ç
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
    
        self.canvas.create_oval(x1, y1, x2, y2, outline = color, fill = bg_color, width = l_width, tags=(title_text, "planet"))
        if title_text != "":
            self.canvas.create_text(title_x, title_y, fill=color, font="Arial 15", text=title_text.title(), tags=(title_text, "planet", "planet_label"))
    
    # Render solar system.
    def add_solar_system_panel(self):
        self.canvas.create_rectangle(25, 25, 1025, 235, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(50, 60, fill=self._default_dark_color, anchor=tk.W, font="Arial 23", text="Planets in our Solar System ")
        for planet in self.solar_system.planets:
            self.add_planet(planet.get_relative_planet_canvas_x() ,120 ,planet.get_relative_planet_canvas_diameter(), planet.name)
    
    # Render Footer. 
    def add_footer(self):
        self.canvas.create_rectangle(25, 700, 1025, 750, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(516, 725, fill=self._default_dark_color, font="Arial 12", text="Planets are displayed to scale; distances between Mars, Jupiter, Saturn, and Uranus have been condensed to fit the screen.")
    
    # Render Query Panel.
    def add_query_input_panel(self):
        self.canvas.create_rectangle(305, 260, 1025, 320, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width)
        self.canvas.create_text(325, 290, fill=self._default_dark_color, anchor=tk.W, font="Arial 18", text="Type a query:")
        # Add User form entry field.
        self._query_input = tk.Entry(self, bg="black", highlightbackground = self._default_dark_color, highlightcolor = self._default_color, foreground=self._default_color, textvariable = self._user_text_input_value, font = ("Arial", 18))
        self._query_input.place(x=440, y=274, width=460)
        # Add query submit button ( Wanted to style this but there is a bug for Mac so just leaving stock).
        self._query_button = tk.Button( text="Search", font = ("Arial", 18), command=self.query_handler )
        self._query_button.place(x=910, y=274)
    
    #Render Info Panel.
    def add_query_display_panel(self):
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

    
    # Rendeer Dwarf Planet Panel.
    def add_dwarf_planet_panel(self):
        self.canvas.create_rectangle(25, 260, 280, 675, outline = self._default_dark_color, fill=self._default_dark_fill_color, width=self._default_line_width, tags=("dwarf_planet_panel", "dwarf_planet_panelbackground"))
        self.canvas.create_text(50, 302, width=200, fill=self._default_dark_color, anchor=tk.W, font="Arial 18", text="Dwarf Planets in our Solar System", tags=("dwarf_planet_panel", "dwarf_planet_panel_header", "dwarf_planet_panel_title"))
        self.canvas.create_line(50, 345, 250, 345, fill=self._default_dark_color, width=self._default_line_width, tags=("dwarf_planet_panel", "dwarf_planet_panel_header", "dwarf_planet_panel_header_hr"))
        dwarf_planet_x = 50
        dwarf_planet_y = 375
        for dwarf_planet in self.solar_system.dwarf_planets:
            tmp_tag = "dwarf_planet_panel_" + dwarf_planet.name
            self.canvas.create_text(dwarf_planet_x, dwarf_planet_y, width=200, fill=self._default_color, anchor=tk.W, font="Arial 18", text=dwarf_planet.name.title(), tags=("dwarf_planet_panel", "dwarf_planet_panel_item", tmp_tag))
            dwarf_planet_y += 35
    
    def update_query_display_panel(self, search_result):
        if search_result["q_status"] == "exit":
            sys.exit(1)
        elif search_result["q_status"] == "result":
            self.canvas.itemconfigure(self.canvas_query_result_text, text=self.query_parser.get_query_result().query_result)
        elif search_result["q_status"] == "no_result" or search_result["q_status"] == "help":
            self.canvas.itemconfigure(self.canvas_query_result_text, text=search_result["msg"])
        print(self.query_parser.get_query_result())
        # Clear or set planet info
        self.canvas.itemconfigure(self.canvas_planet_name_text, text=self.query_parser.get_query_result().name)
        self.canvas.itemconfigure(self.canvas_planet_type_text, text=self.query_parser.get_query_result().ptyp)
        self.canvas.itemconfigure(self.canvas_planet_mass_text, text=self.query_parser.get_query_result().mass)
        self.canvas.itemconfigure(self.canvas_planet_sun_text, text=self.query_parser.get_query_result().distance_from_sun)
        self.canvas.itemconfigure(self.canvas_planet_description_text, text=self.query_parser.get_query_result().description)
        self.canvas.itemconfigure(self.canvas_planet_moons_text, text=self.query_parser.get_query_result().moons)
        
    def query_handler(self):
        self.query_parser.set_query(self._user_text_input_value.get())
        self.query_parser.parse_query()
        search_result = self.query_parser.process_query()
        self.update_query_display_panel(search_result)