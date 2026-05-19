from environment.hash_maze import HashMazeEnv

from agent.q_learning_agent import QLearningAgent

from config.settings import EPISODES


def train():

    env = HashMazeEnv()

    agent = QLearningAgent()

    for episode in range(EPISODES):

        state = env.reset()

        done = False

        total_reward = 0

        while not done:

            action = agent.select_action(state)

            next_state, reward, done = env.step(action)

            agent.update(

                state,
                action,
                reward,
                next_state

            )

            state = next_state

            total_reward += reward

        print(
            f"Episode {episode} Reward {total_reward}"
        )


if __name__ == "__main__":

    train()