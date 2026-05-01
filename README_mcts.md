# Monte Carlo Tree Search (MCTS)

## Description
This program implements a simplified version of Monte Carlo Tree Search, used in modern AI systems like AlphaGo.

## Steps in MCTS
1. Selection -> choose best node using UCB1
2. Expansion -> add new child nodes
3. Simulation -> run random play
4. Backpropagation -> update results

## Key Formula (UCB1)
```text
UCB1 = (wins / visits) + sqrt(2 * log(parent_visits) / visits)
```

## Code Components
- `Node` class -> represents tree node
- `GameState` -> defines game logic
- `select()` -> selects best node
- `expand()` -> adds children
- `simulate()` -> random rollout
- `backpropagate()` -> updates scores
- `mcts()` -> main function

## Output
```text
MCTS Best Move: <value>
```

## How to Run
```bash
python mcts.py
```

## Applications
- Board games
- Game-playing AI
- Search problems with very large state spaces

## Limitations
- Depends on number of iterations
- Random simulations may give different results each time
