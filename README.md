# Solar System Information Application

A Python application that provides interactive access to information about planets and dwarf planets in our solar system. The application supports both text-based and graphical user interfaces, with natural language query processing capabilities. The application starts in GUI mode by default for an enhanced user experience.

## AI Transparency Scale (AITS) level 2
AI is used for shaping parts of the activity. This includes initial outlining, concept development, prompting thinking, and/or improving structure/quality of the final output.

- Comments and docstrings created with the help of AI (Cursor).
- The code refactor of the process_query() method in the QueryParser class is based on modified suggestions from AI (Cursor).
- README.md documentation structure, content, and comprehensive usage instructions prepared with the help of AI (Cursor).
- Bug fixes and code improvements implemented with AI assistance (Cursor).
- Query logic enhancements for dwarf planet specific queries implemented with AI assistance (Cursor), following exsisting application design patterns.
- Test updates and validation for new dwarf planet functionality completed with AI assistance (Cursor).
- AI Transparency Analysis was performed with AI assistance (Cursor).

A detailed breakdowm of AITS analysis can be found in AI_Transparency_Analysis.md

## Table of Contents
- [Features](#features)
- [Project Structure](#project-structure)
- [Architecture & Design](#architecture--design)
- [Installation & Setup](#installation--setup)
- [How to Run](#how-to-run)
- [How to Use](#how-to-use)
- [Testing](#testing)
- [Data Format](#data-format)
- [Data Sources](#data-sources)

## Features

- **Dual Interface**: Text-mode console interface and graphical GUI interface (GUI mode is default)
- **Natural Language Queries**: Process natural language questions about planets and dwarf planets
- **Interactive GUI**: Clickable planet representations with hover effects
- **Comprehensive Data**: Information about 8 planets and 5 dwarf planets (sourced from NASA)
- **Statistical Analysis**: Find largest/smallest planets and dwarf planets, moon counts, etc.
- **Extensible Design**: Easy to add new celestial bodies or query types

## Project Structure

```
MSC-Assessment-Solar-System/
├── Classes/                          # Core application classes
│   ├── Constants.py                  # Application constants and configuration
│   ├── Planet.py                     # Planet domain model
│   ├── QueryParser.py                # Natural language query processing
│   ├── QueryResult.py                # Query result data structure
│   ├── SolarSystem.py                # Solar system data container
│   └── SolarSystemGui.py             # Tkinter GUI implementation
├── Functions/                        # Utility functions
│   └── importJsonData.py             # JSON data import utilities
├── data/                            # Data files
│   ├── planets.json                 # Planet data (8 planets)
│   └── dwarf_planets.json           # Dwarf planet data (5 dwarf planets)
├── tests/                           # Unit tests
│   ├── data/                        # Test data files
│   │   ├── broken.json              # Invalid JSON for error testing
│   │   ├── dwarf_planets.json       # Test dwarf planet data
│   │   ├── empty.json               # Empty JSON for edge case testing
│   │   └── planets.json             # Test planet data
│   ├── test_importJsonData.py       # JSON import tests
│   ├── test_Planet.py               # Planet model tests
│   ├── test_QueryParser.py          # Query parser tests
│   └── test_SolarSystem.py          # Solar system tests
├── main.py                          # Application entry point
├── requirements.txt                 # Python dependencies
├── LICENSE                          # Project license
├── README.md                        # This file
├── AI_Transparency_Analysis.md      # AI transparency documentation
└── TEST_PLAN.md                     # Testing strategy and plan
```

## Architecture & Design

### Core Components

1. **Planet Class** (`Classes/Planet.py`)
   - Domain model representing celestial bodies
   - Handles formatting of mass, distance, and moon data
   - Supports both planets and dwarf planets

2. **SolarSystem Class** (`Classes/SolarSystem.py`)
   - Main data container for all celestial bodies
   - Provides search and statistical operations
   - Manages both planets and dwarf planets collections
   - Supports separate queries for planets vs dwarf planets (e.g., smallest planet vs smallest dwarf planet)

3. **QueryParser Class** (`Classes/QueryParser.py`)
   - Processes natural language queries
   - Tokenizes and analyzes user input
   - Maps queries to appropriate data operations
   - Supports complex queries like "largest planet" or "moons of Jupiter"

4. **SolarSystemGui Class** (`Classes/SolarSystemGui.py`)
   - Tkinter-based graphical interface
   - Interactive planet visualization
   - Clickable elements with hover effects
   - Real-time query processing and display

5. **Constants Module** (`Classes/Constants.py`)
   - Centralized configuration management
   - Query keywords and UI commands
   - GUI styling constants
   - Data file paths

### Design Patterns

- **Model-View-Controller (MVC)**: Clear separation between data (Planet/SolarSystem), logic (QueryParser), and presentation (GUI/Console)
- **Strategy Pattern**: Different display modes (text vs GUI) handled through polymorphism
- **Factory Pattern**: Planet objects created from JSON data through SolarSystem
- **Observer Pattern**: GUI updates based on query results

### Data Flow

1. **Initialization**: JSON data → SolarSystem → Planet objects
2. **Query Processing**: User input → QueryParser → Structured query → Data operations
3. **Result Display**: Query results → QueryResult → GUI/Console output

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Installation Steps

1. **Clone or download the repository**
   ```bash
   git clone <repository-url>
   cd MSC-Assessment-Solar-System
   ```

2. **Install dependencies** (if any)
   ```bash
   pip install -r requirements.txt
   ```
   Note: The current `requirements.txt` is empty as the project only uses Python standard library modules.

3. **Verify data files exist**
   - Ensure `data/planets.json` and `data/dwarf_planets.json` are present
   - These contain the celestial body information

## How to Run

### Method 1: Default GUI Mode (Recommended)
```bash
python3 main.py
```
The application will start in GUI mode by default. If you want to choose between modes, the application will prompt you to choose between text-mode or gui-mode. Pressing Enter will default to gui-mode.

### Method 2: Command Line Arguments
```bash
# Run in GUI mode (default)
python3 main.py gui-mode

# Run in text mode
python3 main.py text-mode
```

## How to Use

### Text Mode Interface

The text mode provides a console-based interface for querying solar system data.

**Starting a session:**
```bash
# Explicitly start text mode
python3 main.py text-mode

# Or run without arguments and select text-mode when prompted
python3 main.py
```

**Example queries:**
- `"What is the largest planet?"` - Returns Jupiter with mass information
- `"What is the smallest planet?"` - Returns Mercury (smallest planet by mass)
- `"What is the smallest dwarf planet?"` - Returns Makemake (smallest dwarf planet by mass)
- `"What is the largest dwarf planet?"` - Returns Eris (largest dwarf planet by mass)
- `"Tell me about Mars"` - Returns detailed Mars information
- `"How many moons does Jupiter have?"` - Returns moon count and names
- `"List all planets"` - Returns all planet names
- `"help"` - Shows help message
- `"exit"` or `"quit"` - Exits the application

**Supported query types:**
- **Specific planet queries**: "Tell me about [planet name]"
- **Comparison queries**: "largest", "smallest", "biggest" (for planets or dwarf planets)
- **Dwarf planet queries**: "smallest dwarf planet", "largest dwarf planet"
- **List queries**: "list all planets", "show me planets"
- **Moon queries**: "moons of [planet]", "how many moons"
- **Mass queries**: "mass of [planet]"
- **Distance queries**: "distance from sun", "how far is planet from sun"

### GUI Mode Interface

The GUI mode provides an interactive graphical interface with visual planet representations.

**Starting the GUI:**
```bash
# Start GUI mode (default)
python3 main.py

# Or explicitly specify GUI mode
python3 main.py gui-mode
```

**Interface Layout:**
- **Top Panel**: Visual representation of planets with clickable circles
- **Left Panel**: List of dwarf planets (clickable)
- **Right Panel**: Query input field and search button
- **Bottom Panel**: Detailed information display area
- **Footer**: Scale information

**How to use the GUI:**
1. **Click planets**: Click on any planet circle or name to query it
2. **Click dwarf planets**: Click on any dwarf planet name in the left panel
3. **Type queries**: Use the search box to enter natural language queries
4. **Press Enter**: Submit queries using the Enter key
5. **Hover effects**: Mouse over planets to see cursor change

**GUI Features:**
- **Visual feedback**: Selected planets are highlighted in green
- **Hover effects**: Cursor changes to hand pointer over clickable elements
- **Real-time updates**: Information panel updates immediately
- **Responsive design**: Fixed window size optimized for readability

### Query Examples

**Basic Information:**
- `"Jupiter"` - Get Jupiter's basic information
- `"Tell me about Pluto"` - Get Pluto's details
- `"What is Earth like?"` - Get Earth's description

**Comparative Queries:**
- `"Which planet is largest?"` - Find the planet with greatest mass
- `"What's the smallest planet?"` - Find the planet with smallest mass (excludes dwarf planets)
- `"What's the smallest dwarf planet?"` - Find the dwarf planet with smallest mass
- `"Show me the biggest dwarf planet"` - Find largest dwarf planet

**Moon Queries:**
- `"How many moons does Saturn have?"` - Get Saturn's moon count
- `"What moons does Mars have?"` - List Mars' moons

**List Queries:**
- `"List all planets"` - Show all planet names
- `"What planets are there?"` - Display planet list

**Distance Queries:**
- `"How far is Neptune from the sun?"` - Get Neptune's distance
- `"Distance of Mars from sun"` - Get Mars' orbital distance

## Testing

The project includes comprehensive unit tests for all major components.

**Run all tests:**
```bash
python3 -m unittest discover tests
```

**Run specific test files:**
```bash
# Test planet functionality
python3 -m unittest tests.test_Planet

# Test query parser
python3 -m unittest tests.test_QueryParser

# Test solar system operations
python3 -m unittest tests.test_SolarSystem

# Test JSON import functionality
python3 -m unittest tests.test_importJsonData
```

**Test coverage includes:**
- Planet model operations and formatting
- Query parsing and natural language processing
- Solar system data operations and searches
- JSON data import and error handling
- Edge cases and error conditions

**Testing improvements with more time:**
- **Performance testing**: Benchmark query processing with large datasets and complex queries
- **Memory profiling**: Monitor memory usage during extended operations and large result sets
- **User acceptance testing**: Validate against real-world query patterns and user workflows
- **Cross-platform testing**: Ensure compatibility across different operating systems and Python versions
- **Accessibility testing**: Verify GUI accessibility features and keyboard navigation
- **Regression testing**: Maintain a comprehensive test suite for known bug scenarios
- **Visual testing**: Automated GUI screenshot comparison for UI consistency
- **Security testing**: Input validation and data sanitization tests

## Data Format

The application uses JSON files for data storage with the following structure:

**Planets (`data/planets.json`):**
```json
{
  "planets": [
    {
      "name": "Mercury",
      "description": "Planet description...",
      "mass": 0.33,
      "distance_from_sun": 57.9,
      "diameter_km": 4879.0,
      "moons": []
    }
  ]
}
```

**Dwarf Planets (`data/dwarf_planets.json`):**
```json
{
  "dwarfPlanets": [
    {
      "name": "Pluto",
      "description": "Dwarf planet description...",
      "mass": 0.0146,
      "distance_from_sun": 5906.4,
      "diameter_km": 2376.6,
      "moons": ["Charon", "Nix", "Hydra", "Kerberos", "Styx"]
    }
  ]
}
```

**Data Units:**
- **Mass**: 10^24 kg (e.g., 0.33 = 0.33 × 10^24 kg)
- **Distance**: Billion kilometers from the Sun
- **Diameter**: Kilometers
- **Moons**: Array of moon names (empty array if no moons)

## Data Sources

The planetary data used in this application is sourced from NASA's official planetary fact sheets and solar system data. The information includes:

- **Planetary masses, diameters, and orbital distances** from NASA's Planetary Fact Sheets
- **Moon data** from NASA's planetary satellite information
- **Dwarf planet information** from NASA's solar system exploration data

This ensures the accuracy and reliability of the astronomical data presented in the application.

---

*This application demonstrates object-oriented programming principles, natural language processing, GUI development with Tkinter, and comprehensive testing practices in Python.*