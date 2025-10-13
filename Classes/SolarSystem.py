from Classes.Planet import Planet

class SolarSystem:
    """
    A class to represent the solar system.

    ...

    Attributes
    ----------
    name : str
        Solar system name.
    planet_data : dictionary
        Dictionary containg planet data
    dwarf_planet_data : dictionary
        Dictionary containing dwarf planet data
        
    Methods
    -------
    """
    def __populatePlanets(self, planets, ptyp):
        return_planets = []
        for i in range(len(planets)):
            return_planets.append(Planet(planets[i]["name"], planets[i]["description"], planets[i]["mass"], planets[i]["distanceFromSun"], planets[i]["moons"], ptyp))    
        return return_planets
        
    def __init__(self, name, planet_data = {}, dwarf_planet_data = {}):
        self.name = name
        self.planets = self.__populatePlanets(planet_data["planets"], "planet")
        self.dwarf_planets = self.__populatePlanets(dwarf_planet_data["dwarfPlanets"], "dwarf planet")
    
    def number_of_planets(self):
        return len(self.planets)
    
    def number_of_dwarf_planets(self):
        return len(self.dwarf_planets)
    
    def get_planet_by_name(self, planet_name):
        searched_planet = [planet for planet in self.planets if planet.name == planet_name.title()]
        if not searched_planet:
            return_value = None
        else:
            return_value = searched_planet[0]
        return return_value
    
    def get_list_of_planet_names(self):
        planet_list = []
        for planet in self.planets:
            planet_list.append(planet.name)
        return planet_list
    
    def get_list_of_dwarf_planet_names(self):
        dwarf_planet_list = []
        for dwarf_planet in self.dwarf_planets:
            dwarf_planet_list.append(dwarf_planet.name)
        return dwarf_planet_list
    
    def get_list_of_all_moon_names(self):
        moon_list = []
        for planet in self.planets:
            moon_list.extend(planet.moons)
        for dwarf_planet in self.dwarf_planets:
            moon_list.extend(dwarf_planet.moons)
        return moon_list
    
    def get_list_of_all_planet_and_dwarf_planet_names(self):
        all_list = self.get_list_of_planet_names()
        dwarf_planet_list = self.get_list_of_dwarf_planet_names()
        all_list.extend(dwarf_planet_list)
        return all_list
    
    def __str__(self):
        return f"Name: {self.name}, Planets: {self.number_of_planets()}, Dwarf Planets: {self.number_of_dwarf_planets()}"
    