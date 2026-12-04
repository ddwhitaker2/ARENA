"""
This file will be to control the variables of the arena.
"""

# Map dimensions
# The world is split into 450 modifiable grids
# Each grid can have events, loot, enemies, etc.
MAP_WIDTH = 50
MAP_HEIGHT = 50

# Sector settings
SECTOR_WIDTH = 5
SECTOR_HEIGHT = 5

SECTOR_COLUMNS = MAP_WIDTH // SECTOR_WIDTH 
SECTOR_ROWS = MAP_HEIGHT // SECTOR_HEIGHT
TOTAL_SECTORS = SECTOR_COLUMNS * SECTOR_ROWS
TOTAL_TILES =  MAP_WIDTH * MAP_HEIGHT

# World settings:
DEFAULT_WATERLEVEL = 0.0
DEFAULT_TEMPERATURE = 20.0
DEFAULT_VEGETATION = 0.0

# Monsters/Muts
MAP_ENTITIES = 0

# Terrain types
TERRAIN_GRASS = "grass"
TERRAIN_FOREST = "forest"
TERRAIN_ROCKS = "rocks"
TERRAIN_WATER = "water"
TERRAIN_MOUNTAIN = "mountain"
TERRAIN_SAND = "sand"


# Player Settings
PLAYER_HEALTH = 100

