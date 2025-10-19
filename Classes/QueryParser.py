"""Parsing utilities for natural-language-like queries about the solar system.

The `QueryParser` class converts a free-text query into structured lists like
planet names, dwarf planets, moons, question words, data properties, and simple
UI commands, and then produces appropriate console output using a provided
`SolarSystem` data source.
Comments and docstrings created with the help of AI (Cursor).
"""
import re
from Classes.Constants import DisplayModes, QueryStatus, UICommands, QueryKeywords, DefaultMessages

class QueryParser:
    """Parse natural-language-like queries for solar system lookups.

    Maintains internal lists of known entities (planets, dwarf planets, moons,
    and the Sun) as well as supported data properties and command/"UI" words.

    Attributes
    - _display_mode (str): text or gui mode.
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

    def __init__(self, solar_system, display_mode, query_result):
        """Create a QueryParser.

        Args:
            solar_system (SolarSystem): Data provider for names and lookups.
        """
        self._display_mode = display_mode
        self._query = ""
        self._query_result = query_result
        self._query_list = []
        self._query_solar_system = solar_system
        self._moon_list = solar_system.get_list_of_all_moon_names()
        self._planet_list = solar_system.get_list_of_planet_names()
        self._dwarf_planet_list = solar_system.get_list_of_dwarf_planet_names()
        self._sun = QueryKeywords.SUN_WORDS
        self._mass_direct_alt_words = QueryKeywords.MASS_WORDS
        self._planet_direct_alt_words = QueryKeywords.PLANET_WORDS
        self._moons_direct_alt_words = QueryKeywords.MOON_WORDS
        self._solar_system_alt_words = QueryKeywords.SOLAR_SYSTEM_WORDS
        self._dwarf_planet_alt_words = QueryKeywords.DWARF_PLANET_WORDS
        self._solar_system_mass_large_words = QueryKeywords.LARGEST_WORDS
        self._solar_system_mass_small_words = QueryKeywords.SMALLEST_WORDS
        self._sun_alt_words = QueryKeywords.DISTANCE_WORDS
        self._data_properties_everything_words = QueryKeywords.EVERYTHING_WORDS
        self._data_properties = QueryKeywords.MOON_WORDS + self._mass_direct_alt_words + self._data_properties_everything_words
        self._question_words = ["Which", "which"] + self._planet_direct_alt_words + self._moons_direct_alt_words + self._solar_system_alt_words + self._dwarf_planet_alt_words + self._solar_system_mass_large_words + self._solar_system_mass_small_words + self._sun_alt_words
        self._ui_words = UICommands.ALL_COMMANDS
        self._parsed_query = {
                    "status": True,
                    "planets": [],
                    "dwarf_planets": [],
                    "moons": [],
                    "sun": [],
                    "data_properties": [],
                    "question_words": []
                }
        self._default_return_item_txt = DefaultMessages.NO_VALID_QUERY
        self._default_return_item = {
                            "q_status": QueryStatus.NO_RESULT,
                            "msg": self._default_return_item_txt,
                        }
        print(f"Running in {self._display_mode}")
        
    def get_query_result(self):
        """Get the current query result object.
        
        Returns:
            QueryResult: The current query result instance.
        """
        return self._query_result
    
    def get_solar_system(self):
        """Get the solar system object.
        
        Returns:
            SolarSystem: The solar system instance.
        """
        return self._query_solar_system
    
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

    def _render_single_full_result(self, search_planet):
        """Print the full information for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets.
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            self._query_result.set_query_result(self._default_return_item_txt)  
            return False
        render_result = search_result.render_planet(self._display_mode)
        self._query_result.set_query_result(render_result["query_result"], render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_single_mass_result(self, search_planet):
        """Print only the mass information for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets.
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = search_result.render_mass(self._display_mode)
        self._query_result.set_query_result(render_result["query_result"], render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True

    def _render_single_distance_from_sun_result(self, search_planet):
        """Print only the distance-from-Sun for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets.
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            self._query_result.set_query_result(self._default_return_item_txt)
            return False
        render_result = search_result.render_distance_from_sun(self._display_mode)
        self._query_result.set_query_result(render_result["query_result"], render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True

    def _render_sun_message(self):
        """Print a hint when the query refers to the Sun without specifics."""
        tmp_output_text = DefaultMessages.SUN_MESSAGE
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text) 
            print(tmp_output_text)
            return True
        # In GUI mode, just set the message without additional planet data
        self._query_result.set_query_result(tmp_output_text)
        return True 
        
    def _render_number_planets(self):
        """Print the counts of planets and dwarf planets in the system."""
        tmp_output_text = f"There are {self._query_solar_system.get_number_of_planets()} planets and {self._query_solar_system.get_number_of_dwarf_planets()} dwarf planets"
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text) 
            print(tmp_output_text)
            return True
        # In GUI mode, just set the message without additional planet data
        self._query_result.set_query_result(tmp_output_text)
        return True 
    
    def _render_largest_planet(self):
        """Print the largest planet in the system"""
        largest_planet = self._query_solar_system.get_largest_planet()
        if not largest_planet:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = largest_planet.render_largest(self._display_mode)
        self._query_result.set_query_result(f"{render_result["Name"]} is the largest planet. {render_result["query_result"]}", render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_smallest_planet(self):
        """Print the smallest planet in the system"""
        smallest_planet = self._query_solar_system.get_smallest_planet()
        if not smallest_planet:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = smallest_planet.render_smallest(self._display_mode)
        self._query_result.set_query_result(f"{render_result["Name"]} is the smallest planet. {render_result["query_result"]}", render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_smallest_dwarf_planet(self):
        """Print the smallest dwarf planet in the system"""
        smallest_dwarf_planet = self._query_solar_system.get_smallest_dwarf_planet()
        if not smallest_dwarf_planet:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = smallest_dwarf_planet.render_smallest(self._display_mode)
        self._query_result.set_query_result(f"{render_result["Name"]} is the smallest dwarf planet. {render_result["query_result"]}", render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_largest_dwarf_planet(self):
        """Print the largest dwarf planet in the system"""
        largest_dwarf_planet = self._query_solar_system.get_largest_dwarf_planet()
        if not largest_dwarf_planet:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = largest_dwarf_planet.render_smallest(self._display_mode)
        self._query_result.set_query_result(f"{render_result["Name"]} is the largest dwarf planet. {render_result["query_result"]}", render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_in_planet_list(self, the_planet):
        """Print whether `the_planet` is in the planet list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        tmp_output_text = f"{the_planet} is in the list of planets."
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text) 
            print(tmp_output_text)
            return True
        search_result = self._query_solar_system.get_any_planet_type_by_name(the_planet)
        render_result = search_result.render_planet(self._display_mode)
        self._query_result.set_query_result(tmp_output_text, render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])
        return True
        
    def _render_in_dwarf_planet_list(self, the_planet):
        """Print whether `the_planet` is in the dwarf planet list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            return False
        tmp_output_text = f"{the_planet} is in the list of dwarf planets."
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text) 
            print(tmp_output_text)
            return True
        search_result = self._query_solar_system.get_any_planet_type_by_name(the_planet)
        render_result = search_result.render_planet(self._display_mode)
        self._query_result.set_query_result(tmp_output_text, render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])
        return True
    
    def _render_not_in_either_list(self, the_planet):
        """Print that `the_planet` is not in either planet or dwarf list.

        Returns:
            bool: False if `the_planet` is falsy, otherwise True after printing.
        """
        if not the_planet:
            return False
        tmp_output_text = f"{the_planet} is not in the list of planets or dwarf planets."
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text) 
            print(tmp_output_text)
            return True
        search_result = self._query_solar_system.get_any_planet_type_by_name(the_planet)
        render_result = search_result.render_planet(self._display_mode)
        self._query_result.set_query_result(tmp_output_text, render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])
        return True
    
    def _render_single_moons_result(self, search_planet):
        """Print the moon count and names for a single body by name.

        Args:
            search_planet (str | None): Name of the body to print.

        Returns:
            bool: True if a body was found and printed; otherwise False.
        """
        if not search_planet:
            return False
        # Search planets.
        search_result = self._query_solar_system.get_any_planet_type_by_name(search_planet)
        if not search_result:
            self._query_result.set_query_result(self._default_return_item_txt) 
            return False
        render_result = search_result.render_number_of_moons_with_name_list(self._display_mode)
        self._query_result.set_query_result(render_result["query_result"], render_result["Name"], render_result["Description"], render_result["Mass"], render_result["Distance_from_the_sun"], render_result["Moons"], render_result["Type"])  
        return True
    
    def _render_combined_planet_list(self):
        """Print list of all planets and dwarf planets with clear separation.

        Returns:
            bool: True.
        """
        planet_names = self._query_solar_system.get_list_of_planet_names()
        dwarf_planet_names = self._query_solar_system.get_list_of_dwarf_planet_names()
        
        planets_text = ', '.join(planet_names)
        dwarf_planets_text = ', '.join(dwarf_planet_names)
        
        tmp_output_text = f"Planets: {planets_text}\nDwarf planets: {dwarf_planets_text}"
        if self._display_mode == DisplayModes.TEXT_MODE:
            self._query_result.set_query_result(tmp_output_text)
            print(tmp_output_text)
            return True
        # In GUI mode, just set the message without additional planet data
        self._query_result.set_query_result(tmp_output_text)
        return True
    
    def _process_ui_commands(self):
        """Interpret UI words like Help/Exit/Quit and return a command dict.

        Returns:
            dict | None: Command dict if a UI word is found, or None.
        """
        # check for ui commands and return dictionary.
        tmp_return_item = self._default_return_item
        for ui_word in self._parsed_query["ui_words"]:
            match ui_word.lower():
                case UICommands.HELP:
                    self._query_result.set_query_result()
                    tmp_return_item = {
                        "q_status": QueryStatus.HELP,
                        "msg": DefaultMessages.HELP_MESSAGE
                    }
                case UICommands.EXIT:
                    self._query_result.set_query_result()
                    tmp_return_item = {
                        "q_status": QueryStatus.EXIT,
                        "msg": DefaultMessages.EXIT_MESSAGE
                    }
                case UICommands.QUIT:
                    self._query_result.set_query_result()
                    tmp_return_item = {
                        "q_status": QueryStatus.EXIT,
                        "msg": DefaultMessages.EXIT_MESSAGE
                    }
                case _:
                    tmp_return_item = None
                        
        return tmp_return_item
    
    def process_query(self):
        """Produce a response for the current parsed query.
        
        This method processes the parsed query and routes it to appropriate
        rendering methods based on the query content. The logic has been
        refactored to reduce nesting and improve readability.

        Returns:
            dict: Query result dictionary with status and message:
                {
                    "q_status": str,  # "result", "no_result", "help", or "exit"
                    "msg": str        # Response message or method name
                }
        """
        # Calculate buckets used for routing of awnsers.
        planets = self._parsed_query["planets"]
        dwarf_planets = self._parsed_query["dwarf_planets"]
        moons = self._parsed_query["moons"]
        sun = self._parsed_query["sun"]
        question_words = self._parsed_query["question_words"]
        data_properties = self._parsed_query["data_properties"]
        ui_words = self._parsed_query["ui_words"]
        
        # Calculate counts used for routing of awnsers.
        p_dp_m_s_count = len(planets) + len(dwarf_planets) + len(moons) + len(sun)
        query_word_count = len(question_words)
        datp_count = len(data_properties)
        ui_count = len(ui_words)

        # UI-only commands take priority unless other query words present ( exit quick ).
        if ui_count >= 1 and p_dp_m_s_count == 0 and query_word_count == 0 and datp_count == 0:
            ui_return = self._process_ui_commands()
            return ui_return if ui_return else self._default_return_item

        # If nothing recognized, return default no_result ( exit quick ).
        if not self._parsed_query["status"] or (p_dp_m_s_count == 0 and query_word_count == 0 and datp_count == 0):
            return self._default_return_item

        # Combine planets, dwarf_planets, and moons into one list.
        query_bodies = planets + dwarf_planets + moons

        # No specific query_bodies but question about the solar system (largest/smallest/count).
        if p_dp_m_s_count == 0 and query_word_count >= 1:
            # Calculate word lists.
            query_planet_present = any(q in self._solar_system_alt_words for q in question_words) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
            query_dwarf_planet_present = any(q in self._dwarf_planet_alt_words for q in question_words) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
            query_word_smallest = any(q in self._solar_system_mass_small_words for q in question_words) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
            query_word_largest = any(q in self._solar_system_mass_large_words for q in question_words) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
            query_word_count = any(q in self._planet_direct_alt_words for q in question_words) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
            query_word_all_prop = any(q in self._data_properties_everything_words for q in data_properties) # List comprehension https://www.geeksforgeeks.org/python/python-list-comprehension/
    
            # Handle dwarf planet specific queries
            if query_dwarf_planet_present and query_word_largest and not query_word_count:
                self._render_largest_dwarf_planet()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_largest_dwarf_planet()"}
            if query_dwarf_planet_present and query_word_smallest and not query_word_count:
                self._render_smallest_dwarf_planet()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_smallest_dwarf_planet()"}
            
            # Handle planet specific queries (excluding dwarf planets)
            if query_planet_present and query_word_largest and not query_word_count and not query_dwarf_planet_present:
                self._render_largest_planet()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_largest_planet()"}
            if query_planet_present and query_word_smallest and not query_word_count and not query_dwarf_planet_present:
                self._render_smallest_planet()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_smallest_planet()"}
            if query_planet_present and query_word_count and not query_word_all_prop:
                self._render_number_planets()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_number_planets()"}
            if query_planet_present and query_word_count and query_word_all_prop:
                self._render_combined_planet_list()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_combined_planet_list()"}
            # Handle general planet queries like "What planets are there" without specific list keywords
            if query_planet_present and not query_word_smallest and not query_word_largest and not query_dwarf_planet_present:
                self._render_combined_planet_list()
                return {"q_status": QueryStatus.RESULT, "msg": "_render_combined_planet_list()"}
            
        # Sun-only mention.
        if len(sun) == 1 and len(query_bodies) == 0:
            self._render_sun_message()
            return {"q_status": QueryStatus.RESULT, "msg": "_render_sun_message()"}

        # Distance from the Sun for a single body.
        if len(sun) == 1 and len(query_bodies) == 1:
            self._render_single_distance_from_sun_result(query_bodies[0])
            return {"q_status": QueryStatus.RESULT, "msg": f"_render_single_distance_from_sun_result({query_bodies[0]})"}

        # More than one body mentioned return warning.
        if p_dp_m_s_count >= 2:
            return {
                "q_status": QueryStatus.NO_RESULT,
                "msg": f"You have entered {p_dp_m_s_count} planets, only 1 planet or dwarf planet can be processed in a single query."
            }

        # Exactly one body and no params return full info.
        if p_dp_m_s_count == 1 and query_word_count == 0 and datp_count == 0:
            self._render_single_full_result(query_bodies[0])
            return {"q_status": QueryStatus.RESULT, "msg": f"_render_single_full_result({query_bodies[0]})"}

        # Handle the specific case where "moon" is treated as a generic term, not a specific moon name
        if (len(moons) == 1 and moons[0] == "Moon" and 
            len(planets) == 0 and len(dwarf_planets) == 0 and 
            any(word.lower() == "moon" for word in self._query_list)):
            return self._default_return_item

        # Exactly one body with parameters.
        if p_dp_m_s_count == 1 and (datp_count >= 1 or query_word_count >= 1):
            # Question words like membership in planets list (check first).
            if len(question_words) >= 1 and "Planets" in question_words:
                if query_bodies[0] in self._planet_list:
                    self._render_in_planet_list(query_bodies[0])
                    return {"q_status": QueryStatus.RESULT, "msg": f"_render_in_planet_list({query_bodies[0]})"}
                if query_bodies[0] in self._dwarf_planet_list:
                    self._render_in_dwarf_planet_list(query_bodies[0])
                    return {"q_status": QueryStatus.RESULT, "msg": f"_render_in_dwarf_planet_list({query_bodies[0]})"}
                self._render_not_in_either_list(query_bodies[0])
                return {"q_status": QueryStatus.RESULT, "msg": f"_render_not_in_either_list({query_bodies[0]})"}

            # Data properties (check after membership questions).
            if len(data_properties) >= 1:
                for tmp_property in data_properties:
                    if tmp_property in self._data_properties_everything_words:
                        self._render_single_full_result(query_bodies[0])
                        return {"q_status": QueryStatus.RESULT, "msg": f"_render_single_full_result({query_bodies[0]})"}
                    if tmp_property in self._mass_direct_alt_words:
                        self._render_single_mass_result(query_bodies[0])
                        return {"q_status": QueryStatus.RESULT, "msg": f"_render_single_mass_result({query_bodies[0]})"}
                    if tmp_property in self._moons_direct_alt_words:
                        self._render_single_moons_result(query_bodies[0])
                        return {"q_status": QueryStatus.RESULT, "msg": f"_render_single_moons_result({query_bodies[0]})"}

        # Handle queries with moons but no planets/dwarf planets specified
        if len(moons) >= 1 and len(planets) == 0 and len(dwarf_planets) == 0:
            return self._default_return_item
        
        # Handle queries with data properties but no specific celestial body (ambiguous queries)
        if p_dp_m_s_count == 0 and datp_count >= 1:
            return self._default_return_item

        # Fallback.
        return self._default_return_item
    
    def __str__(self):
        """Return a short string representation of the query state."""
        return f"Query: {self._query}"

