import argparse
import csv
from collections import Counter
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src.agents.q_learning import QLearningAgent
from src.config import EPISODES, EPSILON_DECAY, EPSILON_MIN
from src.env import SnakeEnv

WINDOW = 100


def train(env, agent, episodes, seed):
    history = []
    for episode in range(episodes):
        obs, _ = env.reset(seed=seed if episode == 0 else None)
        total, done, eaten = 0.0, False, Counter()
        while not done:
            action = agent.act(obs)
            next_obs, reward, terminated, truncated, info = env.step(action)
            agent.update(obs, action, reward, next_obs, terminated)
            obs, total, done = next_obs, total + reward, terminated or truncated
            eaten[info["eaten"]] += 1
        history.append({
            "episode": episode,
            "return": round(total, 4),
            "score": info["score"],
            "steps": info["steps"],
            "length": info["length"],
            "collision": int(terminated),
            "poison": eaten["trujacy"],
            "bonus": eaten["bonus"],
            "epsilon": round(agent.epsilon, 4),
        })
        agent.epsilon = max(EPSILON_MIN, agent.epsilon * EPSILON_DECAY)
        if (episode + 1) % 500 == 0:
            last = history[-500:]
            print(f"epizod {episode + 1}: sredni wynik {np.mean([h['score'] for h in last]):.1f}, "
                  f"kolizje {np.mean([h['collision'] for h in last]):.0%}, eps {agent.epsilon:.3f}")
    return history


def save_results(history, agent, out):
    out.mkdir(parents=True, exist_ok=True)
    np.save(out / "q_table.npy", agent.q)
    with open(out / "history.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=history[0].keys())
        writer.writeheader()
        writer.writerows(history)

    fig, axes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
    for ax, key, label in zip(axes, ["score", "return"], ["Wynik punktowy", "Zwrot"]):
        values = np.array([h[key] for h in history])
        ax.plot(values, alpha=0.3, label="epizod")
        ax.plot(np.arange(WINDOW - 1, len(values)), np.convolve(values, np.ones(WINDOW) / WINDOW, "valid"),
                label=f"srednia kroczaca ({WINDOW})")
        ax.set_ylabel(label)
        ax.legend()
    axes[-1].set_xlabel("Epizod")
    fig.tight_layout()
    fig.savefig(out / "learning_curve.png", dpi=120)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--episodes", type=int, default=EPISODES)
    parser.add_argument("--level", type=int, default=1)
    parser.add_argument("--shaping", action="store_true")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    env = SnakeEnv(level=args.level, shaping=args.shaping)
    agent = QLearningAgent(env.observation_space.nvec, env.action_space.n, seed=args.seed)
    history = train(env, agent, args.episodes, args.seed)
    out = Path("results") / f"q_learning_level{args.level}{'_shaping' if args.shaping else ''}_seed{args.seed}"
    save_results(history, agent, out)
    print(f"Zapisano wyniki w {out}")


if __name__ == "__main__":
    main()
