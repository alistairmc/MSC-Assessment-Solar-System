"""Core container for `Planet` and dwarf planet objects and name utilities.

This module provides the `SolarSystem` class which serves as the main data
container for managing planets and dwarf planets, including search functionality,
statistical operations, and formatted output methods.
Comments and docstrings created with the help of AI (Cursor).
"""
from Classes.Planet import Planet

class SolarSystem:
    """Container for planets and dwarf planets in a solar system.

    Attributes
    - name (str): Name of the solar system instance.
    - planets (list[Planet]): Loaded list of planets.
    - dwarf_planets (list[Planet]): Loaded list of dwarf planets.
    """
    def __populate_planets(self, planets, ptyp):
        """Create 'Planet' objects from raw dictionaries.
        
        Private helper method to convert raw planet data dictionaries
        into Planet objects with the specified type.

        Args:
            planets (list[dict]): Input list of planet dictionaries.
            ptyp (str): Type label to assign (e.g. "planet", "dwarf planet").

        Returns:
            list[Planet]: Constructed Planet objects.
        """
        return_planets = []
        for planet in planets:
            return_planets.append(Planet(
                planet["name"], planet["description"], planet["mass"],
                planet["diameter_km"], planet["distance_from_sun"],
                planet["moons"], ptyp))
        return return_planets
        
    def __init__(self, name, planet_data=None, dwarf_planet_data=None):
        """Initialize a SolarSystem.

        Args:
            name (str): Friendly name for the system.
            planet_data (dict): JSON-like structure with key "planets".
            dwarf_planet_data (dict): JSON-like structure with key "dwarfPlanets".
        """
        self.name = name
        planet_data = planet_data if planet_data is not None else {"planets": []}
        dwarf_planet_data = dwarf_planet_data if dwarf_planet_data is not None else {"dwarfPlanets": []}
        self.planets = self.__populate_planets(planet_data["planets"], "planet")
        self.dwarf_planets = self.__populate_planets(dwarf_planet_data["dwarfPlanets"], "dwarf planet")
    
    def get_number_of_planets(self):
        """Return the number of planets."""
        return len(self.planets)
    
    def get_number_of_dwarf_planets(self):
        """Return the number of dwarf planets."""
        return len(self.dwarf_planets)
    
    def get_planet_by_name(self, planet_name):
        """Return the 'Planet' with a matching name, if present.

        Args:
            planet_name (str): Name to search for.

        Returns:
            Planet | None: Matched planet or None if not found.
        """
        searched_planet = [planet for planet in self.planets if planet.name == planet_name.title()]
        if not searched_planet:
            return_value = None
        else:
            return_value = searched_planet[0]
        return return_value
    
    def get_dwarf_planet_by_name(self, dwarf_planet_name):
        """Return the 'Dwarf Planet' with a matching name, if present.

        Args:
            dwarf_planet_name (str): Name to search for.

        Returns:
            Dwarf Planet | None: Matched dwarf planet or None if not found.
        """
        searched_dwarf_planet = [
            dwarf_planet for dwarf_planet in self.dwarf_planets
            if dwarf_planet.name == dwarf_planet_name.title()]
        if not searched_dwarf_planet:
            return_value = None
        else:
            return_value = searched_dwarf_planet[0]
        return return_value
    
    def get_any_planet_type_by_name(self, any_type_planet_name):
        """Return the 'Planet' or 'Dwarf Planet' with a matching name, if present.

        Args:
            any_type_planet_name (str): Name to search for.

        Returns:
            Planet | None: Matched planet or dwarf planet or None if not found.
        """
        searched_any_type_planet = [
            planet for planet in self.planets
            if planet.name == any_type_planet_name.title()]
        if not searched_any_type_planet:
            searched_any_type_planet = [
                dwarf_planet for dwarf_planet in self.dwarf_planets
                if dwarf_planet.name == any_type_planet_name.title()]
        
        if not searched_any_type_planet:
            return_value = None
        else:
            return_value = searched_any_type_planet[0]
        return return_value
    
    def get_list_of_planet_names(self):
        """Return a list of planet names."""
        planet_list = []
        for planet in self.planets:
            planet_list.append(planet.name)
        return planet_list
    
    def get_smallest_planet(self):
        """Return the 'Planet' with the smallest mass (excluding dwarf planets).

        Returns:
            Planet | None: Matched planet or None if not found.
        """
        tmp_dict = {}
        for planet in self.planets:
            tmp_dict.update({ planet.name : planet.mass })
        if not tmp_dict:
            return None
        # https://www.projectpro.io/recipes/find-maximum-and-minimum-values-in-matrix
        min_key = min(tmp_dict, key=tmp_dict.get)
        return self.get_planet_by_name(min_key)
    
    def get_smallest_dwarf_planet(self):
        """Return the 'Dwarf Planet' with the smallest mass.

        Returns:
            Planet | None: Matched dwarf planet or None if not found.
        """
        tmp_dict = {}
        for dwarf_planet in self.dwarf_planets:
            tmp_dict.update({ dwarf_planet.name : dwarf_planet.mass })
        if not tmp_dict:
            return None
        # https://www.projectpro.io/recipes/find-maximum-and-minimum-values-in-matrix
        min_key = min(tmp_dict, key=tmp_dict.get)
        return self.get_dwarf_planet_by_name(min_key)
        
    def get_largest_planet(self):
        """Return the 'Planet' with the largest mass (excluding dwarf planets).

        Returns:
            Planet | None: Matched planet or None if not found.
        """
        tmp_dict = {}
        for planet in self.planets:
            tmp_dict.update({ planet.name : planet.mass })
        if not tmp_dict:
            return None
        # https://www.projectpro.io/recipes/find-maximum-and-minimum-values-in-matrix
        max_key = max(tmp_dict, key=tmp_dict.get)
        return self.get_planet_by_name(max_key)
    
    def get_largest_dwarf_planet(self):
        """Return the 'Dwarf Planet' with the largest mass.

        Returns:
            Planet | None: Matched dwarf planet or None if not found.
        """
        tmp_dict = {}
        for dwarf_planet in self.dwarf_planets:
            tmp_dict.update({ dwarf_planet.name : dwarf_planet.mass })
        if not tmp_dict:
            return None
        # https://www.projectpro.io/recipes/find-maximum-and-minimum-values-in-matrix
        max_key = max(tmp_dict, key=tmp_dict.get)
        return self.get_dwarf_planet_by_name(max_key)

    def get_list_of_dwarf_planet_names(self):
        """Return a list of dwarf planet names."""
        dwarf_planet_list = []
        for dwarf_planet in self.dwarf_planets:
            dwarf_planet_list.append(dwarf_planet.name)
        return dwarf_planet_list
    
    def get_list_of_all_moon_names(self):
        """Return a combined list of all moon names across bodies."""
        moon_list = []
        for planet in self.planets:
            moon_list.extend(planet.moons)
        for dwarf_planet in self.dwarf_planets:
            moon_list.extend(dwarf_planet.moons)
        return moon_list
    
    def get_list_of_all_planet_and_dwarf_planet_names(self):
        """Return a combined list of all planet and dwarf planet names."""
        all_list = self.get_list_of_planet_names()
        dwarf_planet_list = self.get_list_of_dwarf_planet_names()
        all_list.extend(dwarf_planet_list)
        return all_list

    def get_formatted_list_of_all_planet_and_dwarf_planet_names(self):
        """Return a combined list of all planet and dwarf planet names formatted."""
        return ', '.join(self.get_list_of_all_planet_and_dwarf_planet_names())

    def get_dictionary_of_all_planet_and_dwarf_planet_names_with_mass(self):
        """Return a combined dictionary of all planet and dwarf planet names with mass as key:value pair."""
        all_dict = {}
        for planet in self.planets:
            all_dict.update({ planet.name : planet.mass })
        for planet in self.dwarf_planets:
            all_dict.update({ planet.name : planet.mass })
        return all_dict
    
    def __str__(self):
        """Return a concise description of the solar system contents."""
        return f"Name: {self.name}, Planets: {self.get_number_of_planets()}, Dwarf Planets: {self.get_number_of_dwarf_planets()}"
    