import Arena_config
import Arena_render
import random

# We need to create a basic class that will manage all of the map sectors

# Terrain Types
TERRAIN_TYPES = [
    Arena_config.TERRAIN_FOREST,
    Arena_config.TERRAIN_GRASS,
    Arena_config.TERRAIN_MOUNTAIN,
    Arena_config.TERRAIN_ROCKS,
    Arena_config.TERRAIN_SAND,
    Arena_config.TERRAIN_WATER
]

class sector:
    def __init__ (self, sector_id, x, y):
        self.sector_id = sector_id
        self.x = x
        self.y = y
        
        # These vars will be adjustable
        self.temperature = 20.0
        self.water_level = 0
        self.vegetation = 0.0
        self.terrain = []

def generate_terrain():
    terrain = []
    
    for i in range(Arena_config.MAP_WIDTH):
        terrain_row = []
        for j in range(Arena_config.MAP_HEIGHT):
            terrain_row.append(random.choice(TERRAIN_TYPES))
        terrain.append(terrain_row)
    return terrain
        
    

                
                
        