"""
Oefening 2: Gittins Index
==========================
"""
import math
import random


def calculate_gittins_index(n, X, t, gamma=0.9):
    if n == 0:
        return float('inf')
    else:
        exploration_term = math.sqrt((gamma * math.log(t)) / (2 * n))
        return X / n + exploration_term


class GittinsAgent:
    def __init__(self, num_arms):
        self.num_arms = num_arms
        self.counts = [0] * num_arms
        self.rewards = [0] * num_arms
        self.t = 1

    def select_arm(self):
        # TODO: kies de arm met de hoogste Gittins index
        # in plaats van de hoogste gemiddelde reward
        indices = []
        for arm in range(self.num_arms):
            indices.append(calculate_gittins_index(self.counts[arm], self.rewards[arm], self.t))
        return max(range(self.num_arms), key=lambda arm: indices[arm])

    def update(self, arm, reward):
        self.counts[arm] += 1
        self.rewards[arm] += reward
        self.t += 1


# Simpele test
if __name__ == "__main__":
    # Quick Gittins index check
    idx = calculate_gittins_index(10, 5, 100)
    print(f"Gittins index (n=10, X=5, t=100): {idx:.4f}\n")

    # Simulated bandit with 3 arms and fixed true means
    true_means = [0.2, 0.8, 0.5]
    agent = GittinsAgent(num_arms=len(true_means))

    for step in range(1, 16):
        chosen_arm = agent.select_arm()
        # Sample a noisy reward around the chosen arm's true mean
        reward = random.gauss(true_means[chosen_arm], 0.2)
        agent.update(chosen_arm, reward)

        print(
            f"Step {step:2d} | t={agent.t:2d} | arm={chosen_arm} | "
            f"reward={reward:+.3f} | counts={agent.counts} | "
            f"rewards={[round(r, 2) for r in agent.rewards]}"
        )