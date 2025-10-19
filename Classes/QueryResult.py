"""Domain model for query result used throughout the application.

Defines the `QueryResult` class to store and manage query results
from solar system queries, including planet information and display data.
Comments and docstrings created with the help of AI (Cursor).
"""
class QueryResult:
    
    def __init__(self, query_result = "", name = "", description = "", mass = "", distance_from_sun = "", moons = "", ptyp = ""):
        """Initialize a Query Result instance.

        Args:
            name (str): Name of the body.
            description (str): Short textual description.
            mass (str): Mass value expressed in 10^24 kg.
            distance_from_sun (str): Distance from the Sun in billion km.
            moons (str): List of moon names.
            ptyp (str): Body type label(s).
            query_result: (str) query result text.
        """
        self.name = name
        self.ptyp = ptyp
        self.mass = mass
        self.distance_from_sun = distance_from_sun
        self.moons = moons
        self.description = description
        self.query_result = query_result   
    
    def set_query_result(self, query_result = "", name = "", description = "", mass = "", distance_from_sun = "", moons = "", ptyp = ""):
        """Set all query result properties.
        
        Args:
            query_result (str): The main query result text.
            name (str): Name of the celestial body.
            description (str): Description of the body.
            mass (str): Formatted mass string.
            distance_from_sun (str): Formatted distance string.
            moons (str): Formatted moons string.
            ptyp (str): Body type (planet/dwarf planet).
        """
        self.name = name
        self.ptyp = ptyp
        self.mass = mass
        self.distance_from_sun = distance_from_sun
        self.moons = moons
        self.description = description
        self.query_result = query_result   
        
    def __str__(self):
        """Return a concise string representation of the query result."""
        return f"Name: {self.name}, Query Result: {self.query_result}"

