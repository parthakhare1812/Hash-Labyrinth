import random


class QLearningAgent:

    def __init__(self):

        self.q_table = {}

        self.alpha = 0.1
        self.gamma = 0.99
        self.epsilon = 1.0

    def get_q_values(self, state):

        state = tuple(state)

        if state not in self.q_table:

            self.q_table[state] = [0, 0, 0, 0]

        return self.q_table[state]

    def select_action(self, state):

        if random.random() < self.epsilon:

            return random.randint(0, 3)

        q_values = self.get_q_values(state)

        return q_values.index(max(q_values))

    def update(self, state, action, reward, next_state):

        q_values = self.get_q_values(state)

        next_q = max(self.get_q_values(next_state))

        q_values[action] += self.alpha * (

            reward +
            self.gamma * next_q -
            q_values[action]

        )