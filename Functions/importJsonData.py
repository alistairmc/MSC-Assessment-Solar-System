"""Load data from json file at supplied path"""
import json

def importJsonData(file_path) -> dict:
    """
    Load data from json file at supplied path
    
        Parameters:
            file_path (string): path of json file

        Returns:
            (dictionary) representation of the json data
    """
    planet_data = {}
    try:
        with open(file_path) as file__data: # https://www.w3schools.com/python/python_file_open.asp
            planet_data = json.load(file__data) # json load from https://docs.python.org/3/library/json.html
    except Exception as error:
        print(error)
    
    return planet_data

