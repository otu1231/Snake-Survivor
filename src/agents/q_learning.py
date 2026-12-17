import numpy as np

from ..config import ALPHA, EPSILON_START, GAMMA


class QLearningAgent:
    def __init__(self, obs_dims, n_actions, alpha=ALPHA, gamma=GAMMA, epsilon=EPSILON_START, seed=None):
        self.obs_dims = tuple(obs_dims)
        self.q = np.zeros((int(np.prod(self.obs_dims)), n_actions))
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon
        self.rng = np.random.default_rng(seed)

    def state_index(self, obs):
        return np.ravel_multi_index(tuple(obs), self.obs_dims)

    def act(self, obs, greedy=False):
        if not greedy and self.rng.random() < self.epsilon:
            return int(self.rng.integers(self.q.shape[1]))
        return int(np.argmax(self.q[self.state_index(obs)]))

    def update(self, obs, action, reward, next_obs, terminated):
        s, s_next = self.state_index(obs), self.state_index(next_obs)
        target = reward if terminated else reward + self.gamma * self.q[s_next].max()
        self.q[s, action] += self.alpha * (target - self.q[s, action])
