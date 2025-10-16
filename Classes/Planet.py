"""Domain model for planetary bodies used throughout the application.

Defines the `Planet` class and simple helpers to present key properties in a
human-readable format for text-mode output.
Comments and docstrings created with the help of AI (Cursor).
"""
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
    
    def __init__(self, name, description, mass, diameter_km, distance_from_sun, moons, ptyp = None):
        """Initialize a Planet instance.

        Args:
            name (str): Name of the body.
            description (str): Short textual description.
            mass (float): Mass value expressed in 10^24 kg.
            distance_from_sun (float): Distance from the Sun in billion km.
            moons (list[str]): List of moon names.
            ptyp (str | list[str]): Body type label(s).
        """
        self.name = name
        self.description = description
        self.mass = mass
        self.mass_unit = "x 10 to the power of 24 kg"
        self.diameter_km = diameter_km
        self.distance_from_sun = distance_from_sun
        self.distance_from_sun_unit = "billion km"
        self.moons = moons
        self.ptyp = ptyp if ptyp is not None else []
    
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
    
    def print_text_mode(self):
        """Print all key properties in a compact, human-readable form.

        Intended for CLI-style output; does not return a value.
        """
        print(f"Name: {self.name}")
        print(f"Type: {self.ptyp.title()}")
        print(f"Mass: {self.get_formated_mass()}")
        print(f"Distance from the Sun: {self.get_formated_distance_from_sun()}")
        print(f"Moons: {self.get_formated_moons()}")
        print(f"Description: {self.description}")
    
    def print_mass_text_mode(self):
        """Print only the body's name and mass with units.

        Intended for CLI-style output; does not return a value.
        """
        print(f"Name: {self.name}")
        print(f"Mass: {self.get_formated_mass()}")
    
    def print_distance_from_sun_text_mode(self):
        """Print only the body's name and distance from the Sun with units.

        Intended for CLI-style output; does not return a value.
        """
        print(f"Name: {self.name}")
        print(f"Distance from the Sun: {self.get_formated_distance_from_sun()}")
    
    def print_number_of_moons_with_name_list_text_mode(self):
        """Print the number of moons and, if present, their names.

        Produces grammatically correct output for zero, one, or multiple moons.
        Intended for CLI-style output; does not return a value.
        """
        num_moons = self.get_number_of_moons()
        if num_moons == 1:
            print(f"{self.name} has {num_moons} moon, named {self.get_formated_moons()}.")
        elif num_moons >= 2:
            print(f"{self.name} has {num_moons} moons, their names are {self.get_formated_moons()}.")
        else:
            print(f"{self.name} has no moons.")
    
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

