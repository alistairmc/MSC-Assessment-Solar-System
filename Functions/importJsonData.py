"""Utility to load JSON data from a provided filesystem path.

Exposes a single function `importJsonData` returning a dictionary parsed from
the given JSON file. Errors are printed and an empty dictionary is returned on
failure.
Comments and docstrings created with the help of AI (Cursor).
"""
import json

def importJsonData(file_path) -> dict:
    """Load and parse a JSON file from `file_path`.

    Args:
        file_path (str): Path to a JSON file on disk.

    Returns:
        dict: Parsed JSON data; empty dict if reading or parsing fails.
    """
    planet_data = {}
    try:
        with open(file_path, encoding="utf-8") as file__data: # https://www.w3schools.com/python/python_file_open.asp
            planet_data = json.load(file__data) # json load from https://docs.python.org/3/library/json.html
    except (OSError, json.JSONDecodeError) as error:
        return { "error" : error }
    
    return planet_data

