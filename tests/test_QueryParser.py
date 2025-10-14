"""Unit tests for QueryParser covering parsing and processing behavior.

This suite validates token cleaning, parsing buckets, and high-level
process_query flows such as help/exit, full info, mass property, and
membership checks.
"""

import unittest
from unittest.mock import patch #https://docs.python.org/3/library/unittest.mock.html
from Functions.importJsonData import importJsonData

from Classes.SolarSystem import SolarSystem
from Classes.QueryParser import QueryParser


class QueryParserTest(unittest.TestCase):
    """Test cases for QueryParser integrated with a real SolarSystem dataset."""
    def setUp(self) -> None:
        """Load dataset and initialize QueryParser with a SolarSystem instance."""
        self.planet_data = importJsonData("./data/planets.json")
        self.dwarf_planet_data = importJsonData("./data/dwarf_planets.json")
        self.the_solar_system = SolarSystem(
            "The Solar System", self.planet_data, self.dwarf_planet_data)
        self.query = QueryParser(self.the_solar_system)
        self.query_list = ["Tell me everything about Saturn?", "How massive is Neptune?", "Is Pluto in the list of planets?", \
            "How many moons does Earth have?", "Is Pluto larger than Mars?", "How far is Earth from the Sun",
            "List all planets in our solar system.", "Which planet is the largest?", "How many dwarf planets are there in our solar system?", \
            "Which planet has the most moons?", "help", "quit"]

    def tearDown(self) -> None:
        """Clean up between tests (placeholder)."""
        # No resources to clean up currently
        return None

    def test_setQuery(self):
        """set_query should echo the input raw query string."""
        for item in self.query_list:
            self.assertEqual(self.query.set_query(item), item)

    def test_parse_query(self):
        """parse_query should return a dict and not raise errors."""
        for item in self.query_list:
            self.query.set_query(item)
            result = self.query.parse_query()
            self.assertIsInstance(result, dict)


    def test_help_returns_message(self):
        """process_query should return a help message when 'help' is parsed."""
        self.query.set_query("help")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertIsInstance(result, str)
        self.assertIn("help", result.lower())

    def test_exit_returns_exit(self):
        """process_query should return the string 'exit' when 'exit' is parsed."""
        self.query.set_query("exit")
        self.query.parse_query()
        result = self.query.process_query()
        self.assertEqual(result, "exit")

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

    def test_single_planet_full_info_calls_printer(self):
        """Single planet with no properties should call full result printer."""
        self.query.set_query("Saturn")
        self.query.parse_query()
        with patch.object(QueryParser, "_print_single_full_result", return_value=True) as mocked:
            _ = self.query.process_query()
            mocked.assert_called_once()

    def test_mass_property_calls_mass_printer(self):
        """Including 'Mass' should call the mass-only printer path."""
        self.query.set_query("Saturn Mass")
        self.query.parse_query()
        with patch.object(QueryParser, "_print_single_mass_result", return_value=True) as mocked:
            _ = self.query.process_query()
            mocked.assert_called_once()

    def test_membership_question_paths(self):
        """Membership question should call the dwarf-planet membership branch for Pluto."""
        self.query.set_query("Pluto Planets")
        self.query.parse_query()
        # Pluto is a dwarf planet in the provided dataset
        with patch.object(QueryParser, "_print_in_dwarf_planet_list") as mocked_dwarf, \
                patch.object(QueryParser, "_print_in_planet_list") as mocked_planet, \
                patch.object(QueryParser, "_print_not_in_either_list") as mocked_neither:
            _ = self.query.process_query()
            mocked_dwarf.assert_called()
            mocked_planet.assert_not_called()
            mocked_neither.assert_not_called()


if __name__ == '__main__':
    unittest.main()
