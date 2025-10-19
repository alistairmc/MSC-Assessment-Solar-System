"""Domain model for planetary bodies used throughout the application.

Defines the `Planet` class and simple helpers to present key properties in a
human-readable format for text-mode output.
Comments and docstrings created with the help of AI (Cursor).
"""
from Classes.Constants import DisplayModes, PlanetProperties
class Planet:
    """Represent a planet or dwarf planet in the solar system.

    Attributes
    - name (str): Planet name.
    - description (str): Short description of the body.
    - mass (float): Mass value in 10^24 kg units.
    - mass_unit (str): Unit label for mass.
    - diameter_km (float): Diameter in km.
    - distance_from_sun (float): Distance from the Sun in billion km.
    - distance_from_sun_unit (str): Unit label for distance.
    - moons (list[str]): Names of moons.
    - ptyp (str | list[str]): Body type, e.g. "planet" or "dwarf planet".
    """
    
    def __init__(self, name, description, mass, diameter_km, distance_from_sun, moons, ptyp=None, selected=False):
        """Initialize a Planet instance.

        Args:
            name (str): Name of the body.
            description (str): Short textual description.
            mass (float): Mass value expressed in 10^24 kg.
            diameter_km (float): Diameter in kilometers.
            distance_from_sun (float): Distance from the Sun in billion km.
            moons (list[str]): List of moon names.
            ptyp (str | list[str]): Body type label(s).
            selected (bool): GUI selected state (default: False).
        """
        self.name = name
        self.description = description
        self.mass = mass
        self.mass_unit = PlanetProperties.MASS_UNIT
        self.diameter_km = diameter_km
        self.distance_from_sun = distance_from_sun
        self.distance_from_sun_unit = PlanetProperties.DISTANCE_UNIT
        self.moons = moons
        self.ptyp = ptyp if ptyp is not None else []
        self.selected = selected
    
    def get_number_of_moons(self):
        """Return the number of moons for this body.

        Returns:
            int: Count of moons.
        """
        return len(self.moons)
    
    def get_formated_mass(self):
        """Return a human-readable mass string with units.

        Returns:
            str: Mass string, e.g. "5.97 x 10 to the power of 24 kg".
        """
        return f"{self.mass} {self.mass_unit}"
    
    def get_formated_distance_from_sun(self):
        """Return a human-readable distance-from-Sun string with units.

        Returns:
            str: Distance string in billion km.
        """
        return f"{self.distance_from_sun} {self.distance_from_sun_unit}"
    
    def get_formated_moons(self):
        """Return a comma-separated list of moon names.

        Returns:
            str: Comma-separated moon names; empty string if none.
        """
        return ', '.join(self.moons)
    
    def render_planet(self, display_mode):
        """Print all key properties in a compact, human-readable form.

        In text-mode prints values and returns dict, gui-mode just returns dict
        """
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": f"Here is all the info I have for {self.name}."
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(return_val["query_result"])
            print(f"Name: {return_val["Name"]}")
            print(f"Type: {return_val["Type"]}")
            print(f"Mass: {return_val["Mass"]}")
            print(f"Distance from the Sun: {return_val["Distance_from_the_sun"]}")
            print(f"Moons: {return_val["Moons"]}")
            print(f"Description: {return_val["Description"]}")
            
        return return_val 
    
    def render_mass(self, display_mode):
        """Print only the body's name and mass with units.

        In text-mode prints values and returns dict, gui-mode just returns dict
        """
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": f"The mass of {self.name} is {self.get_formated_mass()}."
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(return_val["query_result"])
        
        return return_val 
    
    def render_largest(self, display_mode):
        """Print only the largest body's name and mass with units.

        In text-mode prints values and returns dict, gui-mode just returns dict
        """
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": f"{self.name} is the largest {self.ptyp}, with a mass of {self.get_formated_mass()}."
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(return_val["query_result"])
        
        return return_val 

    def render_smallest(self, display_mode):
        """Print only the smallest body's name and mass with units.

        In text-mode prints values and returns dict, gui-mode just returns dict
        """
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": f"{self.name} is the smallest {self.ptyp}, with a mass of {self.get_formated_mass()}."
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(return_val["query_result"])
        
        return return_val 

    def render_distance_from_sun(self, display_mode):
        """Print only the body's name and distance from the Sun with units.

        In text-mode prints values and returns dict, gui-mode just returns dict
        """
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": f"{self.name} is {self.get_formated_distance_from_sun()} from the Sun."
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(return_val["query_result"])
            
        return return_val 
    
    def render_number_of_moons_with_name_list(self, display_mode):
        """Print the number of moons and, if present, their names.

        Produces grammatically correct output for zero, one, or multiple moons.
        In text-mode prints values and returns dict, gui-mode just returns dict
        
        Args:
            display_mode (str): Display mode ("text-mode" or "gui-mode").
        """
        num_moons = self.get_number_of_moons()
        tmp_query_result = ""
        if num_moons == 1:
            tmp_query_result = f"{self.name} has {num_moons} moon, named {self.get_formated_moons()}."
        elif num_moons >= 2:
            tmp_query_result = f"{self.name} has {num_moons} moons, their names are {self.get_formated_moons()}."
        else:
            tmp_query_result = f"{self.name} has no moons."
        
        return_val = {
            "Name": self.name,
            "Type": self.ptyp.title(),
            "Mass": self.get_formated_mass(),
            "Distance_from_the_sun": self.get_formated_distance_from_sun(),
            "Moons": self.get_formated_moons(),
            "Description": self.description,
            "query_result": tmp_query_result
        }
        
        if display_mode == DisplayModes.TEXT_MODE:
            print(tmp_query_result)
            
        return return_val      

    def get_relative_planet_canvas_x(self):
        """Calculates the relative x position for display on canvas.

        Returns:
            int: x position. 
        """
        if self.distance_from_sun <= 300:
            x_pos = int(self.distance_from_sun * 1.5)
        else:
            x_pos = int(self.distance_from_sun / 4.3) + 300
        return x_pos
    
    def get_relative_planet_canvas_diameter(self):
        """Calculates the relative diameter for display on canvas.

        Returns:
            int: diameter. 
        """
        diam = int(self.diameter_km / 1000)
        return diam
    
    def __str__(self):
        """Return a concise string representation of the planet/dwarf planet."""
        return f"Name: {self.name}, Type:{self.ptyp}, Number of moons: {self.get_number_of_moons()}, Description: {self.description}"

