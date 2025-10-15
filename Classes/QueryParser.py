"""Parsing utilities for natural-language-like queries about the solar system.

The `QueryParser` class converts a free-text query into structured buckets like
planet names, dwarf planets, moons, question words, data properties, and simple
UI commands, and then produces appropriate console output using a provided
`SolarSystem` data source.
"""
import re

class QueryParser:
    """Parse natural-language-like queries for solar system lookups.

    Maintains internal lists of known entities (planets, dwarf planets, moons,
    and the Sun) as well as supported data properties and command/"UI" words.

    Attributes
    - _query (str): The raw input query.
    - _query_list (list[str]): Tokenized, cleaned words from the query.
    - _query_solar_system (SolarSystem): Backing data source.
    - _moon_list (list[str]): Known moon names.
    - _planet_list (list[str]): Known planet names.
    - _dwarf_planet_list (list[str]): Known dwarf planet names.
    - _sun (list[str]): Contains "Sun" for matching.
    - _data_properties (list[str]): Supported property keywords.
    - _question_words (list[str]): Supported question words.
    - _ui_words (list[str]): UI commands like Help/Exit.
    - _parsed_query (dict): Structured representation of the last parse.
    - _help_text (str): Short help message.
    """   

    def __init__(self, solar_system):
        """Create a QueryParser.

        Args:
            solar_system (SolarSystem): Data provider for names and lookups.
        """
        self._query = ""
        self._query_list = []
        self._query_solar_system = solar_system
        self._moon_list = solar_system.get_list_of_all_moon_names()
        self._planet_list = solar_system.get_list_of_planet_names()
        self._dwarf_planet_list = solar_system.get_list_of_dwarf_planet_names()
        self._sun = ["Sun", "sun"]
        self._mass_direct_alt_words = ["Big", "Small", "Massive", "Mass", "big", "small", "massive", "mass", "Size", "size"]
        self._planet_direct_alt_words = ["Many", "many", "List", "list"]
        self._moons_direct_alt_words = ["Moon", "Moons",  "moon", "moons"]
        self._solar_system_alt_words = ["Planets", "planets", "Planet", "planet"]
        self._solar_system_mass_large_words = ["Largest", "largest", "Biggest", "biggest"]
        self._solar_system_mass_small_words = ["Smallest", "smallest", "littlest", "littlest"]
        self._sun_alt_words = ["Close", "Far", "Distance", "close", "far", "distance"]
        self._data_properties = ["Everything", "Moons", "All", "everything", "moons", "all"] + self._mass_direct_alt_words
        self._question_words = ["Which", "which"] + self._planet_direct_alt_words + self._moons_direct_alt_words + self._solar_system_alt_words + self._solar_system_mass_large_words + self._solar_system_mass_small_words + self._sun_alt_words
        self._ui_words = ["Help", "Exit", "Quit", "help", "exit", "quit"]
        self._parsed_query = {
                    "status": True,
                    "planets": [],
                    "dwarf_planets": [],
                    "moons": [],
                    "sun": [],
                    "data_properties": [],
                    "question_words": []
                }
        self.default_return_item = {
                            "ui_command": "no_result",
                            "msg": "No valid query to search, try 'help' for instructions.",
                        }
        
    def __get_items_from_list(self, the_list):
        """Return matched items from the given list based on current query words.

        Args:
            the_list (list[str]): Candidate words to check against.

        Returns:
            list[str]: Items from 'the_list' present in the query (case-insensitive match by title-case).
        """
        item_list = []
        for item in self._query_list:
            # Check if word is in the list.
            if item.title() in the_list:
                item_list.append(item.title())
        return item_list
    
    def __clean_string(self, the_string):
        """Clean a string, preserving alphanumerics, spaces, hyphens and underscores.

        Args:
            the_string (str): Input text to sanitize.

        Returns:
            str: Cleaned text.
        """
        return re.sub(r'[^a-zA-Z0-9 _-]', '', the_string) # modified from https://flexiple.com/python/remove-non-alphanumeric-characters-python
    
    def set_query(self, new_query):
        """Set the raw query and compute the token list.

        Args:
            new_query (str): Raw user input.

        Returns:
            str: The stored raw query.
        """
        self._query = new_query
        self._query_list = self.__clean_string(new_query).split()
        return self._query

    def get_query(self):
        """Return the current raw query string."""
        return self._query

    def get_parsed_query(self):
        """Return the most recently parsed query structure."""
        return self._parsed_query
    
    def parse_query(self):
        """Parse the current query into structured buckets.

        Returns:
            dict: Structure containing status, entities, properties, question words and UI words.
        """
        tmp_status = False
        # Count lists if all empty not a valid query set status to False.
        tmp_valid_test = self.__get_items_from_list(self._planet_list) + self.__get_items_from_list(self._dwarf_planet_list) + self.__get_items_from_list(self._moon_list) + self.__get_items_from_list(
            self._sun) + self.__get_items_from_list(self._data_properties) + self.__get_items_from_list(self._question_words) + self.__get_items_from_list(self._ui_words)
        if len(tmp_valid_test) > 0:
            tmp_status = True
        # Sanitise the query and break into word tokens.
        self._parsed_query = {
                    "status": tmp_status,
                    "planets": self.__get_items_from_list(self._planet_list),
                    "dwarf_planets": self.__get_items_from_list(self._dwarf_planet_list),
                    "moons": self.__get_items_from_list(self._moon_list),
                    "sun": self.__get_items_from_list(self._sun),
                    "data_properties": self.__get_items_from_list(self._data_properties),
                    "question_words": self.__get_items_from_list(self._question_words),
                    "ui_words": self.__get_items_from_list(self._ui_words),
                }
        return self._parsed_query

    def _print_single_full_result(self, search_planet):
        """Print the full information for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            return False
        search_result.print_text_mode()
        return True
    
    def _print_single_mass_result(self, search_planet):
        """Print only the mass information for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            return False
        search_result.print_mass_text_mode()
        return True

    def _print_single_distance_from_sun_result(self, search_planet):
        """Print only the distance-from-Sun for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            return False
        search_result.print_distance_from_sun_text_mode()
        return True

    def _print_sun_message(self):
        """Print a hint when the query refers to the Sun without specifics."""
        print("I have no specific information on the Sun, you can ask questions like 'How far is pluto from the sun?',")
    
    def _print_number_planets(self):
        """Print the counts of planets and dwarf planets in the system."""
        print(f"There are {self._query_solar_system.get_number_of_planets()} planets and {self._query_solar_system.get_number_of_dwarf_planets()} dwarf planets") 
    
    def _print_largest_planet(self):
        """Print the largest planet in the system"""
        largest_planet = self._query_solar_system.get_largest_planet()
        if not largest_planet:
            return False
        else:
            largest_planet.print_mass_text_mode()
            return True
    
    def _print_smallest_planet(self):
        """Print the smallest planet in the system"""
        smallest_planet = self._query_solar_system.get_smallest_planet()
        if not smallest_planet:
            return False
        else:
            smallest_planet.print_mass_text_mode()
            return True
    
    def _print_in_planet_list(self, the_planet):
        """Print whether `the_planet` is in the planet list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            return False
        print(f"{the_planet} is in the list of planets.")
        return True
        
    def _print_in_dwarf_planet_list(self, the_planet):
        """Print whether `the_planet` is in the dwarf planet list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            return False
        print(f"{the_planet} is in the list of dwarf planets.")
        return True
        
    def _print_not_in_either_list(self, the_planet):
        """Print that `the_planet` is not in either planet or dwarf list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            return False
        print(f"{the_planet} is not in the list of planets or dwarf planets.")
        return True
    
    def _print_single_moons_result(self, search_planet):
        """Print the moon count and names for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search result
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            return False
        search_result.print_number_of_moons_with_name_list_text_mode()
        return True
        
    def _process_ui_commands(self):
        """Interpret UI words like Help/Exit/Quit and return a command dict.

        Returns:
            dict | None: Command dict if a UI word is found, or None.
        """
        # check for ui commands and return dictionary
        tmp_return_item = self.default_return_item
        for ui_word in self._parsed_query["ui_words"]:
            match ui_word.lower():
                case "help":
                    tmp_return_item = {
                        "ui_command": "help",
                        "msg": "To use this system type a query about a planet, use Exit to quit the application or help for this message."
                    }
                case "exit":
                    tmp_return_item = {
                        "ui_command": "exit",
                        "msg": "Thanks for using this application, Goodbye!"
                    }
                case "quit":
                    tmp_return_item = {
                        "ui_command": "exit",
                        "msg": "Thanks for using this application, Goodbye!"
                    }
                case _:
                    tmp_return_item = None
                        
        return tmp_return_item
    
    def process_query(self):
        """Produce a response for the current parsed query.

        Returns:
            dict {
                "ui_command": "",
                "msg": "",
                }
        """
        
        # Count search params and switch based on number.
        p_dp_m_s_count = len(self._parsed_query["planets"]) + len(self._parsed_query["dwarf_planets"]) + len(self._parsed_query["moons"]) + len(self._parsed_query["sun"])
        qw_count = len(self._parsed_query["question_words"])
        datp_count = len(self._parsed_query["data_properties"])
        ui_command = len(self._parsed_query["ui_words"])
        
        # Setup default return dictionary data.
        return_item = self.default_return_item
        
        # Main text process condition _parsed_query status is true and we have at least 1 other command.
        if self._parsed_query["status"] and (p_dp_m_s_count >= 1 or qw_count >= 1 or datp_count >= 1):
         
            # Temporary planet list containing all planets and dwarf planets.
            tmp_planet = self._parsed_query["planets"] + self._parsed_query["dwarf_planets"]
            
            #print(f"{p_dp_m_s_count}:{datp_count}:{qw_count}")

            # No planets, dwarf planets or moons, check for solar system questions.
            if p_dp_m_s_count == 0 and qw_count >= 1:
                # Check if asking about size of planet ( Largest / smallest ) or number of planets.
                tmp_planet_condition = False
                tmp_mass_condition = ""
                tmp_num_condition = False
                for tmp_item in self._parsed_query["question_words"]:
                    if tmp_item in self._solar_system_alt_words:
                        tmp_planet_condition = True
                    if tmp_item in self._solar_system_mass_small_words:
                        tmp_mass_condition = "small"
                    if tmp_item in self._solar_system_mass_large_words:
                        tmp_mass_condition = "large"
                    if tmp_item in self._planet_direct_alt_words:
                        tmp_num_condition = True
                # If Planet and largest no number request.
                if tmp_planet_condition and tmp_mass_condition == "large" and not tmp_num_condition:
                    self._print_largest_planet()
                    return_item = {
                            "ui_command": "result", 
                            "msg": "_print_largest_planet()"
                        }
                # If Planet and smallest no number request.
                elif tmp_planet_condition and tmp_mass_condition == "small" and not tmp_num_condition:
                    self._print_smallest_planet()
                    return_item = {
                            "ui_command": "result", 
                            "msg": "_print_smallest_planet()"
                        }
                # If Planet and number request.
                elif tmp_num_condition and tmp_planet_condition:
                    self._print_number_planets()
                    return_item = {
                            "ui_command": "result", 
                            "msg": "_print_number_planets()"
                        }
            # The Sun.
            elif len(self._parsed_query["sun"]) == 1 and len(tmp_planet) == 0:
                return_item = {
                        "ui_command": "result", 
                        "msg": "_print_sun_message()"
                    }
                self._print_sun_message()
            
            # Distance from The Sun.
            elif len(self._parsed_query["sun"]) == 1 and len(tmp_planet) == 1:
                return_item = {
                        "ui_command": "result", 
                        "msg": "_print_single_distance_from_sun_result({tmp_planet[0]})"
                    }
                self._print_single_distance_from_sun_result(tmp_planet[0])
            
            # Single planet, dwarf planet, sun check no parameters.
            elif p_dp_m_s_count == 1 and qw_count == 0 and datp_count == 0:
                # Print the planet info.
                return_item = {
                            "ui_command": "result", 
                            "msg": f"_print_single_full_result({tmp_planet[0]})"
                        }
                self._print_single_full_result(tmp_planet[0])

            # Single planet, dwarf planet check with parameters.
            elif p_dp_m_s_count == 1 and (datp_count >= 1 or qw_count >= 1):
                # Test for single data property
                if len(self._parsed_query["data_properties"]) >= 1:
                    for tmp_property in self._parsed_query["data_properties"]:
                        # Test for propery words, break after print 
                        if tmp_property == "Everything":
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_single_full_result({tmp_planet[0]})"
                                }
                            self._print_single_full_result(tmp_planet[0])
                            break
                        # Mass check
                        elif tmp_property in self._mass_direct_alt_words:
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_single_mass_result({tmp_planet[0]})"
                                }
                            self._print_single_mass_result(tmp_planet[0])
                            break
                        # Moons check
                        elif tmp_property in self._moons_direct_alt_words:
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_single_moons_result({tmp_planet[0]})"
                                }
                            self._print_single_moons_result(tmp_planet[0])
                            break
   
                # Test for single question property
                if len(self._parsed_query["question_words"]) >= 1:
                    if "Planets" in self._parsed_query["question_words"]:
                        if tmp_planet[0] in self._planet_list:
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_in_planet_list({tmp_planet[0]})"
                                }
                            self._print_in_planet_list(tmp_planet[0])
                        elif tmp_planet[0] in self._dwarf_planet_list:
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_in_dwarf_planet_list({tmp_planet[0]})"
                                }
                            self._print_in_dwarf_planet_list(tmp_planet[0])
                        else:
                            return_item = {
                                    "ui_command": "result", 
                                    "msg": f"_print_not_in_either_list({tmp_planet[0]})"
                                }
                            self._print_not_in_either_list(tmp_planet[0])
            
            # More than one planet or dwarf planet exit with warning.
            elif p_dp_m_s_count >= 2 :
                return_item = {
                            "ui_command": "no_result", 
                            "msg": f"You have entered {p_dp_m_s_count} planets, only 1 planet or dwarf planet can be processed in a single query."
                        }
            
        elif ui_command >= 1 and p_dp_m_s_count == 0 and qw_count == 0 and datp_count == 0:
            ui_return = self._process_ui_commands()
            # If valid set return_item
            if ui_return:
                return_item = ui_return
                        
        return return_item
    
    def __str__(self):
        """Return a short string representation of the query state."""
        return f"Query: {self._query}"

