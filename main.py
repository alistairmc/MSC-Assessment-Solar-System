"""Application to display information on our solar systems planets and dwarf planets."""
from tkinter import *
from Functions.importJsonData import *
from Classes.QueryParser import QueryParser
from Classes.SolarSystem import SolarSystem
from Classes.SolarSystemUi import SolarSystemUi

  
def main():
    """Main application entry point"""
    
    # Load the data from json into dictionaries.
    planet_data = importJsonData("data/planets.json")
    dwarf_planet_data = importJsonData("data/dwarf_planets.json")
    
    # Create 'The Solar System'.
    the_solar_system = SolarSystem("The Solar System", planet_data , dwarf_planet_data)
    
    # Create the query parser.
    the_query = QueryParser(the_solar_system.get_list_of_planet_names(), the_solar_system.get_list_of_dwarf_planet_names(), the_solar_system.get_list_of_all_moon_names())
    
    # Main loop
    exit_state = False

    while not exit_state:
        use_input = input("Input a question about the planets:") 
        the_query.set_query(use_input)
        the_query.parse_query()
        search_result = the_query.process_query()
        if search_result == "exit":
            exit_state = True
        print(search_result)
    
    # Setup Canvas
    #root = Tk()
    #ui_width = 1024
    #ui_height = 768
    #ui_title = "Solar System Information"
    #ui_bg_color = "black"
    #root.title(ui_title)
    #root.geometry(f"{ui_width}x{ui_height}+0+0")
    #root.resizable(False, False)
    
    #root.columnconfigure(0, weight=1)
    #root.rowconfigure(0, weight=1)
    #solar_system_ui = SolarSystemUi(root)
    #solar_system_ui.grid(column=0, row=0, sticky=(N, W, E, S))
    #solar_system_ui.config(bg = ui_bg_color)
    #solar_system_ui.add_oval(30,30,200,200)
    
    #root.mainloop()
    
if __name__ == "__main__":
    main()