from environment.hash_engine import HashEngine

from config.settings import GRID_SIZE


class MazeGenerator:

    def generate(self, step):

        maze = []

        for y in range(GRID_SIZE):

            row = []

            for x in range(GRID_SIZE):

                hash_value = HashEngine.generate_hash(
                    x,
                    y,
                    step
                )

                wall = HashEngine.is_wall(hash_value)

                row.append({

                    "wall": wall,
                    "hash": hash_value

                })

            maze.append(row)

        return maze