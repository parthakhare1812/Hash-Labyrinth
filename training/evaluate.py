from environment.hash_maze import HashMazeEnv

from agent.q_learning_agent import QLearningAgent


def evaluate():

    env = HashMazeEnv()

    agent = QLearningAgent()

    state = env.reset()

    done = False

    while not done:

        action = agent.select_action(state)

        state, reward, done = env.step(action)

        print(state, reward)


if __name__ == "__main__":

    evaluate()