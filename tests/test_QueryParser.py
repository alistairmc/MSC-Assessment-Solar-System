"""Unit tests for QueryParser covering parsing and processing behavior.

This suite validates token cleaning, parsing buckets, and high-level
process_query flows such as help/exit, full info, mass property, and
membership checks.
"""

import unittest
from Functions.importJsonData import importJsonData
from Classes.SolarSystem import SolarSystem
from Classes.QueryParser import QueryParser
from Classes.QueryResult import QueryResult
from Classes.Constants import DisplayModes, QueryStatus

class QueryParserTest(unittest.TestCase):
    """Test cases for QueryParser integrated with a real SolarSystem dataset."""
    def setUp(self) -> None:
        """Load dataset and initialize QueryParser with a SolarSystem instance."""
        self.planet_data = importJsonData("./data/planets.json")
        self.dwarf_planet_data = importJsonData("./data/dwarf_planets.json")
        self.the_solar_system = SolarSystem(
            "The Solar System", self.planet_data, self.dwarf_planet_data)
        self.query_result = QueryResult()
        self.query = QueryParser(self.the_solar_system, DisplayModes.TEXT_MODE, self.query_result)
        self.query_list = ["Tell me everything about Saturn?", "How massive is Neptune?", "Is Pluto in the list of planets?", "How many moons does Earth have?", "How far is Earth from the Sun", \
             "List all planets in our solar system.", "Which planet is the largest?", "How many planets are there in our solar system?", "Which planet is the smallest?",]

    def tearDown(self) -> None:
        """Clean up between tests (placeholder)."""
        # No resources to clean up currently
        return None
    
    def test_setQuery(self):
        """set_query should echo the input raw query string."""
        for item in self.query_list:  
            self.assertEqual(self.query.set_query(item), item)
            parsed = self.query.parse_query()

    def test_parse_query(self):
        """parse_query should return a dict and not raise errors."""
        for item in self.query_list:
            self.query.set_query(item)
            result = self.query.parse_query()
            self.assertIsInstance(result, dict)        
    
    def test_process_query_all_questions(self):
        """Loop questions and test results are returned"""
        for item in self.query_list: 
            self.query.set_query(item)
            parsed = self.query.parse_query()
            result = self.query.process_query()
            if result["q_status"] == QueryStatus.NO_RESULT:
                print(f"Failed: {item}")
                self.assertEqual(result["q_status"], QueryStatus.RESULT)
            else:
                self.assertEqual(result["q_status"], QueryStatus.RESULT)
    
    def test_process_query_no_result(self):
        """Fail result test no_result is returned"""
        for item in self.query_list: 
            self.query.set_query("Some random question that won't work")
            parsed = self.query.parse_query()
            result = self.query.process_query()
            self.assertEqual(result["q_status"], "no_result")        

    def test_help_returns_message(self):
        """process_query should return a help message when 'help' is parsed."""
        self.query.set_query("help")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result["q_status"], QueryStatus.HELP)

    def test_exit_returns_exit(self):
        """process_query should return the string 'exit' when 'exit' is parsed."""
        self.query.set_query("exit")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result["q_status"], QueryStatus.EXIT)

    def test_parse_sets_status_true_for_known_planet(self):
        """A known planet token should set status True and appear in planets list."""
        self.query.set_query("Saturn")
        parsed = self.query.parse_query()
        self.assertTrue(parsed["status"])
        self.assertIn("Saturn", parsed["planets"])

    def test_set_query_cleans_punctuation(self):
        """set_query should clean punctuation so parsing still recognizes the planet."""
        noisy = "Saturn!!!@@@"
        self.query.set_query(noisy)
        parsed = self.query.parse_query()
        self.assertIn("Saturn", parsed["planets"])

    def test_single_planet_full_info_returns_default_message(self):
        """Single planet with no properties prints info and returns default message."""
        self.query.set_query("Saturn")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result["q_status"], "result")

    def test_mass_property_returns_default_message(self):
        """Including 'Mass' prints mass info and returns default message."""
        self.query.set_query("Saturn Mass")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result["q_status"], "result")

    def test_membership_question_returns_default_message(self):
        """Membership question prints membership info and returns default message."""
        self.query.set_query("Pluto Planets")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result["q_status"], "result")
        
if __name__ == '__main__':
    unittest.main()
