"""Application to display information on solar system planets and dwarf planets.

Provides a text-mode prompt for natural-language-like queries or a simple GUI
canvas display. Data is loaded from JSON files located in 'data/'.
Comments and docstrings created with the help of AI (Cursor).
"""
import sys
from Functions.importJsonData import importJsonData
from Classes.QueryParser import QueryParser
from Classes.SolarSystem import SolarSystem
from Classes.QueryResult import QueryResult
from Classes.Constants import DisplayModes, DataPaths, QueryStatus
  
def main(display_mode):
    """Run the Solar System application.

    Args:
        display_mode (str): Either 'text-mode' or 'gui-mode'.
    """
    
    # Load the planet data from json into dictionaries.
    planet_data = importJsonData(DataPaths.PLANETS_JSON)
    if "error" in planet_data:
        print(f'There was an issue importing the planet json ( {planet_data["error"]} )')
        sys.exit(1)
    
    # Load the dwarf planet data from json into dictionaries.  
    dwarf_planet_data = importJsonData(DataPaths.DWARF_PLANETS_JSON)
    if "error" in dwarf_planet_data:
        print(f'There was an issue importing the dwarf planet json ( {dwarf_planet_data["error"]} )')
        sys.exit(1)
        
    # Create 'The Solar System'.
    the_solar_system = SolarSystem("The Solar System", planet_data , dwarf_planet_data)
    
    # Create the query parser.
    the_query_result = QueryResult()
    the_query = QueryParser(the_solar_system, display_mode, the_query_result)
    
    if display_mode == DisplayModes.TEXT_MODE:
        # Main loop
        exit_state = False
        while not exit_state:
            use_input = input("Input a question about the planets:") 
            the_query.set_query(use_input)
            the_query.parse_query()
            search_result = the_query.process_query()
            match search_result["q_status"]:
                case QueryStatus.EXIT:
                    print(search_result["msg"])
                    exit_state = True
                case QueryStatus.HELP:
                    print(search_result["msg"])
                case QueryStatus.NO_RESULT:
                    print(search_result["msg"])   
    elif display_mode == DisplayModes.GUI_MODE:        
        from Classes.SolarSystemGui import SolarSystemGui
        solar_system_gui = SolarSystemGui(the_solar_system, the_query)
        solar_system_gui.mainloop()
      
def run_application():
    """Main entry point for the Solar System application.
    
    Handles command line arguments and user input to determine display mode,
    then initializes and runs the application.
    """
    input_mode = DisplayModes.GUI_MODE
    # Check for display mode as a param.
    if len(sys.argv) > 1:
        input_param = sys.argv[1]
        # Check input is valid
        if input_param == DisplayModes.TEXT_MODE or input_param == DisplayModes.GUI_MODE:
            input_mode = input_param
    else:
        user_input = input(f"Please select a view mode type either {DisplayModes.TEXT_MODE} or {DisplayModes.GUI_MODE}, pressing enter will default to {DisplayModes.GUI_MODE}: ")
        # Check input is valid
        if user_input == DisplayModes.TEXT_MODE or user_input == DisplayModes.GUI_MODE or user_input == "":
            if user_input == "":
                input_mode = DisplayModes.GUI_MODE
            else:
                input_mode = user_input
        else:
            user_input = input(f"You typed the mode incorrectly type either {DisplayModes.TEXT_MODE} or {DisplayModes.GUI_MODE}, an incorrect value will default to {DisplayModes.GUI_MODE}: ")
            # Check input is valid
            if user_input == DisplayModes.TEXT_MODE or user_input == DisplayModes.GUI_MODE:
                input_mode = user_input
                
    main(input_mode)

if __name__ == "__main__":
    run_application()