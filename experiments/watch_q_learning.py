import argparse

import numpy as np

from src.agents.q_learning import QLearningAgent
from src.env import SnakeEnv


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("q_table", help="ścieżka do pliku q_table.npy")
    parser.add_argument("--level", type=int, default=1)
    parser.add_argument("--episodes", type=int, default=5)
    args = parser.parse_args()

    env = SnakeEnv(render_mode="human", level=args.level)
    agent = QLearningAgent(env.observation_space.nvec, env.action_space.n)
    agent.q = np.load(args.q_table)
    for _ in range(args.episodes):
        obs, _ = env.reset()
        done = False
        while not done:
            obs, _, terminated, truncated, info = env.step(agent.act(obs, greedy=True))
            done = terminated or truncated
        print(f"Koniec epizodu ({'kolizja' if terminated else 'przerwanie'}): {info}")
    env.close()


if __name__ == "__main__":
    main()
