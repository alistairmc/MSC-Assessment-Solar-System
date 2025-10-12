import re

class QueryParser:
    """
    A class to process a string and create query parameters.

    ...

    Attributes
    ----------
    the_query : str
        Query to process.

    Methods
    -------
    """

    def __init__(self, planet_list, dwarf_planet_list, moon_list):
        self._query = ""
        self._query_list = []
        self._moon_list = moon_list
        self._planet_list = planet_list
        self._dwarf_planet_list = dwarf_planet_list
        self._sun = ["Sun"]
        self._data_properties = ["Everything", "Mass", "Distance", "Moons", "All"]
        self._question_words = ["Big", "Small", "Massive", "Close", "Far", "Many", "Has", "Which", "Planet", "Planets", "Moon", "Moons", "Most", "Least", "Dwarf", "Larger", "Smaller", "in"]
        self._ui_words = ["Help", "Exit"]
        self._parsed_query = {
                    "status": True,
                    "planets": [],
                    "dwarf_planets": [],
                    "moons": [],
                    "sun": [],
                    "data_properties": [],
                    "question_words": []
                }
        self._help_text = "To use this system type a query about a planet, use Exit to quit the application or help for this message."
        
    def __get_items_from_list(self, the_list):
        item_list = []
        for item in self._query_list:
            # Check if word is in the list.
            if item.title() in the_list:
                item_list.append(item)
        return item_list
    
    def __clean_string(self, the_string):
        """ Clean string remove all non alpha numeric characters except space, minus and underscore. """
        return re.sub(r'[^a-zA-Z0-9 _-]', '', the_string) # modified from https://flexiple.com/python/remove-non-alphanumeric-characters-python
    
    def set_query(self, new_query):
        self._query = new_query
        self._query_list = self.__clean_string(new_query).split()
        return self._query

    def get_qery(self):
        return self._query

    def get_parsed_query(self):
        return self._parsed_query
    
    def parse_query(self):
        tmp_status = False
        tmp_valid_test = self.__get_items_from_list(self._planet_list) + self.__get_items_from_list(self._dwarf_planet_list) + self.__get_items_from_list(self._moon_list) + self.__get_items_from_list(
            self._sun) + self.__get_items_from_list(self._data_properties) + self.__get_items_from_list(self._question_words) + self.__get_items_from_list(self._ui_words)
        if len(tmp_valid_test) > 0:
            tmp_status = True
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

    def process_query(self):
        if self._parsed_query["status"]:
            return_msg = f"Query: {self._query}"
            
            # Check for UI commands.
            for ui_word in self._parsed_query["ui_words"]:
                match ui_word.lower():
                    case "help":
                        return_msg = self._help_text
                    case "exit":
                        return_msg = "exit"
            
        else:
            return_msg = "No valid query to search, try 'help' for instructions."
        return return_msg
    
    def __str__(self):
        return f"Query: {self._query}"

