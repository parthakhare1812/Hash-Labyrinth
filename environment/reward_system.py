class RewardSystem:

    @staticmethod
    def calculate(alive, reached_goal):

        if reached_goal:
            return 100

        if not alive:
            return -100

        return -1