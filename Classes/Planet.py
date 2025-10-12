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
        Planet mass ( unit to-do )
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
        self.distanceFromSun = distanceFromSun
        self.moons = moons
        self.ptyp = ptyp
    
    def get_number_of_moons(self):
        return len(self.moons)
    
    def __str__(self):
        return f"Name: {self.name}, Type:{self.ptyp}, Number of moons: {self.get_number_of_moons()}"

