import unittest
from Functions.importJsonData import *

from Classes.SolarSystem import SolarSystem
from Classes.QueryParser import QueryParser


class QueryParserTest(unittest.TestCase):
    def setUp(self) -> None:
        self.planet_data = importJsonData("./data/planets.json")
        self.dwarf_planet_data = importJsonData("./data/dwarf_planets.json")
        self.the_solar_system = SolarSystem("The Solar System", self.planet_data, self.dwarf_planet_data)
        self.query = QueryParser(self.the_solar_system.get_list_of_planet_names(), self.the_solar_system.get_list_of_dwarf_planet_names(), self.the_solar_system.get_list_of_all_moon_names())
        self.query_list = ["Tell me everything about Saturn?", "How massive is Neptune?", "Is Pluto in the list of planets?", "How many moons does Earth have?", "Is Pluto larger than Mars?", "How far is Earth from the Sun",
                           "List all planets in our solar system.", "Which planet is the largest?", "How many dwarf planets are there in our solar system?", "Which planet has the most moons?", "help", "quit"]

    def tearDown(self) -> None:
        pass

    def test_setQuery(self):
        for item in self.query_list:
            self.assertEqual(self.query.set_query(item), item)

    def test_parse_query(self):
        for item in self.query_list:
            self.query.set_query(item)
            self.query.parse_query()
            print(self.query.get_query())
            print(self.query.get_parsed_query())
    
if __name__ == '__main__':
    unittest.main()
