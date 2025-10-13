class Planet:
    """
    A class to represent a planet or dwarf planet.

    ...

    Attributes
    ----------
    name : str
        Planet name.
    ptyp : str
        Planet type Dwarf Planet / Planet.
    description : string
        Planet description.
    mass : float
        Planet mass ( mass  )
    distanceFromSun : float
        Planet Distance from sun in billion km.
    moons : list[strings]
        A list containing the names of the moons as strings.
        
    Methods
    -------
    """
    def __init__(self, name, description, mass, distanceFromSun, moons, ptyp = []):
        self.name = name
        self.description = description
        self.mass = mass
        self.mass_unit = "x 10 to the power of 24 kg"
        self.distanceFromSun = distanceFromSun
        self.distanceFromSun_unit = "billion km"
        self.moons = moons
        self.ptyp = ptyp
    
    def get_number_of_moons(self):
        return len(self.moons)
    
    def get_formated_mass(self):
        return f"{self.mass} {self.mass_unit}"
    
    def get_formated_distance_from_sun(self):
        return f"{self.distanceFromSun} {self.distanceFromSun_unit}"
    
    def get_formated_moons(self):
        return ','.join(self.moons)
    
    def __str__(self):
        return f"Name: {self.name}, Type:{self.ptyp}, Number of moons: {self.get_number_of_moons()}, Description: {self.description}"

