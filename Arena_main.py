import Arena_config
import Arena_map
import Arena_render

terrain = Arena_map.generate_terrain()
Arena_render.render_terrain(terrain)