"""Application to display information on solar system planets and dwarf planets.

Provides a text-mode prompt for natural-language-like queries or a simple GUI
canvas display. Data is loaded from JSON files located in 'data/'.
Comments and docstrings created with the help of AI (Cursor).
"""
import sys
from Functions.importJsonData import *
from Classes.QueryParser import QueryParser
from Classes.SolarSystem import SolarSystem

# Global display mode text
text_mode = "text-mode"
gui_mode = "gui-mode"

# Global display mode text
planet_json_path = "./data/planets.json"
dwarf_planet_json_path = "./data/dwarf_planets.json"
  
def main(display_mode):
    """Run the Solar System application.

    Args:
        display_mode (str): Either 'text-mode' or 'gui-mode'.
    """
    
    # Load the planet data from json into dictionaries.
    planet_data = importJsonData(planet_json_path)
    if "error" in planet_data:
        print(f'There was an issue importing the planet json ( {planet_data["error"]} )')
        sys.exit(1)
    
    # Load the planet data from json into dictionaries.  
    dwarf_planet_data = importJsonData(dwarf_planet_json_path)
    if "error" in dwarf_planet_data:
        print(f'There was an issue importing the dwarf planet json ( {dwarf_planet_data["error"]} )')
        sys.exit(1)
        
    # Create 'The Solar System'.
    the_solar_system = SolarSystem("The Solar System", planet_data , dwarf_planet_data)
    
    # Create the query parser.
    the_query = QueryParser(the_solar_system, display_mode)
    
    if display_mode == text_mode:
        print("Running in text mode.")
        
        # Main loop
        exit_state = False

        while not exit_state:
            use_input = input("Input a question about the planets:") 
            the_query.set_query(use_input)
            the_query.parse_query()
            search_result = the_query.process_query()
            match search_result["q_status"]:
                case "exit":
                    print(search_result["msg"])
                    exit_state = True
                case "help":
                    print(search_result["msg"])
                case "no_result":
                    print(search_result["msg"])
                
            
    elif display_mode == gui_mode:
        print("Running in GUI mode.")
        
        # Setup Tkinter variables.
        import tkinter as tk
        from Classes.SolarSystemUi import SolarSystemUi
        root = tk.Tk()
        ui_width = 1032
        ui_height = 768
        ui_grid_min_row = 64
        ui_grid_min_col = 86
        ui_title = "Solar System Information"
        ui_bg_color = "black"
        solar_system_ui_height = ui_grid_min_row * 11
        
        # Setup root window.
        root.title(ui_title)
        root.geometry(f"{ui_width}x{ui_height}+0+0")
        root.resizable(False, False)
        
        # Fixed size 12x12 grid config.
        root.columnconfigure(list(range(12)), weight=1, minsize=ui_grid_min_col) # https://www.reddit.com/r/learnpython/comments/1aye2oz/tkinter_grid_layout_and_rowcolumn_configuring/
        root.rowconfigure(list(range(12)), weight=1, minsize=ui_grid_min_row)
        
        solar_system_ui = SolarSystemUi(the_solar_system, root, width = ui_width, height = solar_system_ui_height)
        solar_system_ui.grid(column=0, row=0, columnspan=12, rowspan=11)
        solar_system_ui.config(bg = ui_bg_color)
        
        # Render planets.
        for planet in the_solar_system.planets:
            solar_system_ui.add_planet(planet.get_relative_planet_canvas_x() ,int(solar_system_ui_height / 4.5) ,planet.get_relative_planet_canvas_diameter(), planet.name)
        
        root.mainloop()
      
if __name__ == "__main__":
    input_mode = text_mode
    # Check for display mode as a param.
    if len(sys.argv) > 1:
        input_param = sys.argv[1]
        # Check input is valid
        if input_param == text_mode or input_param == gui_mode:
            input_mode = input_param
    else:
        user_input = input(f"Please select a view mode type either {text_mode} or {gui_mode}, pressing enter will default to {text_mode}: ")
        # Check input is valid
        if user_input == text_mode or user_input == gui_mode:
            input_mode = user_input
        else:
            user_input = input(f"You typed the mode incorrectly type either {text_mode} or {gui_mode}, an incorrect value will default to {text_mode}: ")
            # Check input is valid
            if user_input == text_mode or user_input == gui_mode:
                input_mode = user_input
                
    main(input_mode)