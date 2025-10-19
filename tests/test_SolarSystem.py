import unittest
from Functions.importJsonData import *

from Classes.SolarSystem import SolarSystem

class SolarSystemTest(unittest.TestCase):
    def setUp(self) -> None:
        self.planet_data = importJsonData("./data/planets.json")
        self.dwarf_planet_data = importJsonData("./data/dwarf_planets.json")
        self.the_solar_system = SolarSystem("The Solar System", self.planet_data , self.dwarf_planet_data)
        
    def tearDown(self) -> None:
        pass
    
    def test_get_number_of_planets(self):
        self.assertEqual(self.the_solar_system.get_number_of_planets(), 8)
    
    def test_get_number_of_dwarf_planets(self):
        self.assertEqual(self.the_solar_system.get_number_of_dwarf_planets(), 5)
    
    def test_get_planet_by_name(self):
        self.assertEqual(self.the_solar_system.get_planet_by_name("Earth").name, "Earth")
    
    def test_get_dwarf_planet_by_name(self):
        self.assertEqual(self.the_solar_system.get_dwarf_planet_by_name("Pluto").name, "Pluto")
    
    def test_get_any_planet_type_by_name_pluto(self):
        self.assertEqual(self.the_solar_system.get_any_planet_type_by_name("Pluto").name, "Pluto")
 
    def test_get_any_planet_type_by_name_Earth(self):
        self.assertEqual(self.the_solar_system.get_any_planet_type_by_name("Pluto").name, "Pluto")
           
    def test_get_planet_by_name_no_planet(self):
        self.assertEqual(self.the_solar_system.get_planet_by_name("Test"), None)
    
    def test_get_list_of_planet_names(self):
        self.assertEqual(self.the_solar_system.get_list_of_planet_names(), ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune'])
    
    def test_get_list_of_dwarf_planet_names(self):
        self.assertEqual(self.the_solar_system.get_list_of_dwarf_planet_names(), ['Pluto', 'Ceres', 'Haumea', 'Makemake', 'Eris'])
    
    def test_get_list_of_all_moon_names(self):
        self.assertEqual(self.the_solar_system.get_list_of_all_moon_names(), ['Moon', 'Phobos', 'Deimos', 'Io', 'Europa', 'Ganymede', 'Callisto', 'Amalthea', 'Himalia', 'Elara', 'Pasiphae', 'Sinope', 'Lysithea', 'Carme', 'Ananke', 'Leda', 'Thebe', 'Adrastea', 'Metis', 'Callirrhoe', 'Themisto', 'Megaclite', 'Taygete', 'Chaldene', 'Harpalyke', 'Kalyke', 'Iocaste', 'Erinome', 'Isonoe', 'Praxidike', 'Autonoe', 'Thyone', 'Hermippe', 'Aitne', 'Eurydome', 'Euanthe', 'Euporie', 'Orthosie', 'Sponde', 'Kale', 'Pasithee', 'Hegemone', 'Mneme', 'Aoede', 'Thelxinoe', 'Arche', 'Kallichore', 'Helike', 'Carpo', 'Eukelade', 'Cyllene', 'Kore', 'Herse', 'S/2000 J11', 'S/2003 J2', 'S/2003 J3', 'S/2003 J4', 'S/2003 J5', 'S/2003 J9', 'S/2003 J10', 'S/2003 J12', 'S/2003 J15', 'S/2003 J16', 'S/2003 J18', 'S/2003 J19', 'S/2003 J23', 'S/2010 J1', 'S/2010 J2', 'S/2011 J1', 'S/2011 J2', 'Mimas', 'Enceladus', 'Tethys', 'Dione', 'Rhea', 'Titan', 'Hyperion', 'Iapetus', 'Phoebe', 'Janus', 'Epimetheus', 'Helene', 'Telesto', 'Calypso', 'Atlas', 'Prometheus', 'Pandora', 'Pan', 'Methone', 'Pallene', 'Polydeuces', 'Daphnis', 'Anthe', 'Aegaeon', 'Ymir', 'Paaliaq', 'Tarvos', 'Ijiraq', 'Suttungr', 'Kiviuq', 'Mundilfari', 'Albiorix', 'Skathi', 'Erriapus', 'Siarnaq', 'Thrymr', 'Narvi', 'Aegir', 'Bebhionn', 'Bergelmir', 'Bestla', 'Farbauti', 'Fenrir', 'Fornjot', 'Hati', 'Hyrrokkin', 'Kari', 'Loge', 'Skoll', 'Surtur', 'Jarnsaxa', 'Greip', 'Tarqeq', 'S/2004 S7', 'S/2004 S12', 'S/2004 S13', 'S/2004 S17', 'S/2006 S1', 'S/2006 S3', 'S/2007 S2', 'S/2007 S3', 'Ariel', 'Umbriel', 'Titania', 'Oberon', 'Miranda', 'Cordelia', 'Ophelia', 'Bianca', 'Cressida', 'Desdemona', 'Juliet', 'Portia', 'Rosalind', 'Belinda', 'Puck', 'Caliban', 'Sycorax', 'Prospero', 'Setebos', 'Stephano', 'Trinculo', 'Francisco', 'Margaret', 'Ferdinand', 'Perdita', 'Mab', 'Cupid', 'Triton', 'Nereid', 'Naiad', 'Thalassa', 'Despina', 'Galatea', 'Larissa', 'Proteus', 'Halimede', 'Psamathe', 'Sao', 'Laomedeia', 'Neso', 'S/2004 N1', 'Charon', 'Nix', 'Hydra', 'Kerberos', 'Styx', "Hi'iaka", 'Namaka', 'Dysnomia'])
    
    def test_get_list_of_all_planet_and_dwarf_planet_names(self):
        self.assertEqual(self.the_solar_system.get_list_of_all_planet_and_dwarf_planet_names(), ['Mercury', 'Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus', 'Neptune', 'Pluto', 'Ceres', 'Haumea', 'Makemake', 'Eris'])
    
    def test_get_formatted_list_of_all_planet_and_dwarf_planet_names(self):
        self.assertEqual(self.the_solar_system.get_formatted_list_of_all_planet_and_dwarf_planet_names(), "Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune, Pluto, Ceres, Haumea, Makemake, Eris")
    
    def test_get_smallest_planet(self):
        self.assertEqual(self.the_solar_system.get_smallest_planet().name, "Mercury")

    def test_get_largest_planet(self):
        self.assertEqual(self.the_solar_system.get_largest_planet().name, "Jupiter")
    
    def test_get_smallest_dwarf_planet(self):
        self.assertEqual(self.the_solar_system.get_smallest_dwarf_planet().name, "Makemake")
    
    def test_get_largest_dwarf_planet(self):
        self.assertEqual(self.the_solar_system.get_largest_dwarf_planet().name, "Eris")
        
    def test_get_dictionary_of_all_planet_and_dwarf_planet_names_with_mass(self):
        self.assertEqual(self.the_solar_system.get_dictionary_of_all_planet_and_dwarf_planet_names_with_mass(), {'Mercury': 0.33, 'Venus': 4.87, 'Earth': 5.97, 'Mars': 0.642, 'Jupiter': 1898.0, 'Saturn': 568.0, 'Uranus': 86.8, 'Neptune': 102.0, 'Pluto': 0.0146, 'Ceres': 0.00094, 'Haumea': 0.00066, 'Makemake': 0.00053, 'Eris': 0.0166})
        
if __name__ == '__main__':
    unittest.main()
