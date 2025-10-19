# Testing Plan

The application is covered by extensive unit tests that will cover all the main classes. These tests will cover the following scenarios:

- Planet model operations and formatting
- Query parsing and natural language processing
- Solar system data operations and searches
- JSON data import and error handling
- Edge cases and error conditions

Unit testing will use the Python ‘unittest’ framework and can be run using ‘python -m unittest discover tests’. 

## Text-mode Testing
In addition to running the unit tests, I will do comprehensive user testing, trying real-world queries in both the text-mode and GUI-mode application. I will be using the following queries to perform this testing:

**Original Scope:**
- Tell me everything about Saturn? 
- How massive is Neptune? 
- Is Pluto in the list of planets? 
- How many moons does Earth have? 

**Basic Information:**
- Get Jupiter's basic information
- Tell me about Pluto
- What is Earth like?

**Comparative Queries:**
- Which planet is largest?
- What's the smallest planet?
- What's the smallest dwarf planet?
- Show me the biggest dwarf planet

**Moon Queries:**
- How many moons does Saturn have?
- What moons does Mars have?

**List Queries:**
- List all planets
- What planets are there?

**Distance Queries:**
- How far is Neptune from the Sun?
- Distance of Mars from the Sun

**UI Queries:**
- help
- exit
- quit

## GUI-mode testing
The GUI testing will cover all the same queries as the text version with the addition of checking that each planet and dwarf planet can be clicked and updates the query. 

Testing that the mouse cursor indicates a clickable item or an item that can be used for text entry.


## Future enhancement to testing
Given a greater timeframe, I would implement the following additional testing:

**Performance testing:** Benchmark query processing with large datasets and complex queries.

**Memory profiling:** Monitor memory usage during extended operations and large result sets.

**User acceptance testing:** Validate against real-world query patterns and user workflows.

**Cross-platform testing:** Ensure compatibility across different operating systems and Python versions.

**Accessibility testing:** Verify GUI accessibility features and keyboard navigation.

**Visual testing:** Automated GUI screenshot comparison for UI consistency.

**Security testing:** Includes input validation and data sanitisation tests.

