import unittest
from Functions.importJsonData import *

class testImportJsonData(unittest.TestCase):
    def setUp(self) -> None:
        self.good_json_file_path = "./data/planets.json"
        self.empty_json_file_path = "./data/empty.json"
        self.wrong_json_file_path = "./data/missing.json"
        self.broken_json_file_path = "./data/broken.json"
        
    def tearDown(self) -> None:
        pass

    def test_good_importJsonData(self):
        self.assertEqual(type(importJsonData(self.good_json_file_path)["planets"]), list)
    
    def test_empty_importJsonData(self):
        self.assertEqual(type(importJsonData(self.empty_json_file_path)), dict)
        
    def test_wrong_importJsonData(self):
        self.assertEqual(type(importJsonData(self.wrong_json_file_path)), dict)
    
    def test_borken_importJsonData(self):
        self.assertEqual(type(importJsonData(self.broken_json_file_path)), dict)
    
if __name__ == '__main__':
    unittest.main()
