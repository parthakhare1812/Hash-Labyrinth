import torch
import torch.optim as optim

from agent.neural_network import PolicyNetwork


class PPOAgent:

    def __init__(self):

        self.model = PolicyNetwork()

        self.optimizer = optim.Adam(
            self.model.parameters(),
            lr=0.001
        )

    def select_action(self, state):

        state = torch.FloatTensor(state)

        logits = self.model(state)

        action = torch.argmax(logits).item()

        return action