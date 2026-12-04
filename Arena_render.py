# This file will be the dictionaries needed to render ascii

import Arena_config

TERRAIN_SYMBOLS = {
    Arena_config.TERRAIN_GRASS: ".",
    Arena_config.TERRAIN_FOREST: "T",
    Arena_config.TERRAIN_ROCKS: "#",
    Arena_config.TERRAIN_WATER: "~",
    Arena_config.TERRAIN_SAND: ":",
    Arena_config.TERRAIN_MOUNTAIN: "^"
}

def render_terrain(terrain):
    for row in terrain:
        render_row = ""
        for tile in row:
             symbol = TERRAIN_SYMBOLS
             render_row += (TERRAIN_SYMBOLS[tile])
        print(render_row)
    return
