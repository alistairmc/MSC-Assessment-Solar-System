import unittest

from Classes.Planet import Planet

class PlanetTest(unittest.TestCase):
    def setUp(self) -> None:
        self.planet = Planet("Mars", "A big red planet where Marvin lives.", 0.642, 6779.0, 227.9, ["Phobos","Deimos"], "planet")
        self.dwarf_planet = Planet("Pluto", "Once a planet now a dwarf planet.", 0.0146, 2376.6, 5906.4, ["Charon","Nix","Hydra","Kerberos","Styx"], "dwarf planet")
        
    def tearDown(self) -> None:
        pass

    def test_get_number_of_moons_planet(self):
        self.assertEqual(self.planet.get_number_of_moons(), 2)
    
    def test_get_number_of_moons_dwarf_planet(self):
        self.assertEqual(self.dwarf_planet.get_number_of_moons(), 5)
    
    def test_get_formated_mass(self):
        self.assertEqual(self.planet.get_formated_mass(), "0.642 x 10 to the power of 24 kg")
        
    def test_get_formated_distance_from_sun(self):
        self.assertEqual(self.planet.get_formated_distance_from_sun(), "227.9 billion km")
    
    def test_get_formated_moons(self):
        self.assertEqual(self.planet.get_formated_moons(), "Phobos, Deimos")
        
if __name__ == '__main__':
    unittest.main()
