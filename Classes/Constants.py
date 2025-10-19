"""Application constants for the Solar System application.

This module contains all the magic strings and constants used throughout
the application to improve maintainability and reduce errors.
Comments and docstrings created with the help of AI (Cursor).
"""

# Display modes
class DisplayModes:
    """Constants for display modes."""
    TEXT_MODE = "text-mode"
    GUI_MODE = "gui-mode"

# Query status values
class QueryStatus:
    """Constants for query result status."""
    RESULT = "result"
    NO_RESULT = "no_result"
    HELP = "help"
    EXIT = "exit"
    ERROR = "error"

# UI command words
class UICommands:
    """Constants for UI command words."""
    HELP = "help"
    EXIT = "exit"
    QUIT = "quit"
    
    # All UI command variations
    ALL_COMMANDS = ["Help", "Exit", "Quit", "help", "exit", "quit"]

# Data file paths
class DataPaths:
    """Constants for data file paths."""
    PLANETS_JSON = "./data/planets.json"
    DWARF_PLANETS_JSON = "./data/dwarf_planets.json"

# Query keywords
class QueryKeywords:
    """Constants for query keywords."""
    
    # Mass-related words
    MASS_WORDS = ["Big", "Small", "Massive", "Mass", "big", "small", "massive", "mass", "Size", "size"]
    
    # Planet-related words
    PLANET_WORDS = ["Many", "many", "List", "list"]
    
    # Moon-related words
    MOON_WORDS = ["Moon", "Moons", "moon", "moons"]
    
    # Solar system words
    SOLAR_SYSTEM_WORDS = ["Planets", "planets", "Planet", "planet"]
    
    # Dwarf planet words
    DWARF_PLANET_WORDS = ["Dwarf", "dwarf"]
    
    # Size comparison words
    LARGEST_WORDS = ["Largest", "largest", "Biggest", "biggest"]
    SMALLEST_WORDS = ["Smallest", "smallest", "littlest", "littlest"]
    
    # Distance words
    DISTANCE_WORDS = ["Close", "Far", "Distance", "close", "far", "distance"]
    
    # Everything/list words
    EVERYTHING_WORDS = ["List", "list", "Everything", "All", "everything", "all"]
    
    # Sun words
    SUN_WORDS = ["Sun", "sun"]

# Default messages
class DefaultMessages:
    """Constants for default messages."""
    NO_VALID_QUERY = "No valid query to search, try 'help' for instructions."
    HELP_MESSAGE = "To use this system type a query about a planet, use Exit to quit the application or help for this message."
    EXIT_MESSAGE = "Thanks for using this application, Goodbye!"
    SUN_MESSAGE = "I have no specific information on the Sun, you can ask questions like 'How far is pluto from the sun?'."

# Planet properties
class PlanetProperties:
    """Constants for planet properties."""
    MASS_UNIT = "x 10 to the power of 24 kg"
    DISTANCE_UNIT = "billion km"
    
    # Property keys for rendering
    NAME_KEY = "Name"
    TYPE_KEY = "Type"
    MASS_KEY = "Mass"
    DISTANCE_KEY = "Distance_from_the_sun"
    MOONS_KEY = "Moons"
    DESCRIPTION_KEY = "Description"
    QUERY_RESULT_KEY = "query_result"

# GUI constants
class GUIConstants:
    """Constants for GUI elements."""
    WINDOW_WIDTH = 1050
    WINDOW_HEIGHT = 768
    WINDOW_TITLE = "Solar System Information"
    BACKGROUND_COLOR = "black"
    
    # Colors
    DEFAULT_COLOR = "#009900"
    LIGHT_COLOR = "#84FF84"
    DARK_COLOR = "#004900"
    DEFAULT_FILL_COLOR = "#002200"
    LIGHT_FILL_COLOR = "#006600"
    DARK_FILL_COLOR = "#001100"
    
    # Line width
    DEFAULT_LINE_WIDTH = 3
    
    # Fonts
    TITLE_FONT = "Arial 23"
    HEADER_FONT = "Arial 18"
    TEXT_FONT = "Arial 15"
    SMALL_FONT = "Arial 12"
    
    # Panel dimensions
    SOLAR_SYSTEM_PANEL = (25, 25, 1025, 235)
    DWARF_PLANET_PANEL = (25, 260, 280, 675)
    QUERY_INPUT_PANEL = (305, 260, 1025, 320)
    QUERY_DISPLAY_PANEL = (305, 345, 1025, 675)
    FOOTER_PANEL = (25, 700, 1025, 750)
    
    # Footer message
    FOOTER_MESSAGE = "Planets are displayed to scale; distances between Mars, Jupiter, Saturn, and Uranus have been condensed to fit the screen."
