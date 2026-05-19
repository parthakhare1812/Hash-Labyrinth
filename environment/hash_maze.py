from environment.maze_generator import MazeGenerator

from environment.reward_system import RewardSystem

from config.settings import GRID_SIZE


class HashMazeEnv:

    def __init__(self):

        self.generator = MazeGenerator()

        self.safe_radius = 2

        self.reset()

    def reset(self):

        self.step_count = 0

        self.agent_pos = [0, 0]

        self.goal = [GRID_SIZE - 1, GRID_SIZE - 1]

        self.maze = self.generate_safe_maze()

        return self.get_state()

    def get_state(self):

        return self.agent_pos

    def generate_safe_maze(self):

        maze = self.generator.generate(self.step_count)

        ax, ay = self.agent_pos

        gx, gy = self.goal

        for y in range(GRID_SIZE):

            for x in range(GRID_SIZE):

                # Safe spawn area
                if abs(x - ax) <= self.safe_radius and abs(y - ay) <= self.safe_radius:

                    maze[y][x]["wall"] = False

                # Safe goal area
                if abs(x - gx) <= 1 and abs(y - gy) <= 1:

                    maze[y][x]["wall"] = False

        return maze

    def step(self, action):

        self.step_count += 1

        x, y = self.agent_pos

        new_x, new_y = x, y

        if action == 0:
            new_y -= 1

        elif action == 1:
            new_y += 1

        elif action == 2:
            new_x -= 1

        elif action == 3:
            new_x += 1

        new_x = max(0, min(GRID_SIZE - 1, new_x))
        new_y = max(0, min(GRID_SIZE - 1, new_y))

        self.maze = self.generate_safe_maze()

        cell = self.maze[new_y][new_x]

        alive = not cell["wall"]

        if alive:

            self.agent_pos = [new_x, new_y]

        reached_goal = self.agent_pos == self.goal

        reward = RewardSystem.calculate(
            alive,
            reached_goal
        )

        done = False

        if not alive:
            done = True

        if reached_goal:
            done = True

        return self.get_state(), reward, done