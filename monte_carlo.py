import random
import math

class Node:
    def __init__(self, state, parent=None):
        self.state = state
        self.parent = parent
        self.children = []
        self.visits = 0
        self.wins = 0

    def is_fully_expanded(self):
        return len(self.children) == len(self.state.get_moves())

    def best_child(self):
        return max(self.children, key=lambda c: c.wins / (c.visits + 1e-6))


class GameState:
    def __init__(self, value):
        self.value = value

    def get_moves(self):
        return [self.value + 1, self.value - 1]

    def is_terminal(self):
        return abs(self.value) >= 5

    def get_result(self):
        return 1 if self.value > 0 else 0


def ucb1(node):
    if node.visits == 0:
        return float('inf')
    return (node.wins / node.visits) + math.sqrt(2 * math.log(node.parent.visits) / node.visits)


def select(node):
    while node.children:
        node = max(node.children, key=ucb1)
    return node


def expand(node):
    moves = node.state.get_moves()
    for move in moves:
        new_state = GameState(move)
        child = Node(new_state, node)
        node.children.append(child)
    return node.children[0]


def simulate(state):
    while not state.is_terminal():
        move = random.choice(state.get_moves())
        state = GameState(move)
    return state.get_result()


def backpropagate(node, result):
    while node:
        node.visits += 1
        node.wins += result
        node = node.parent


def mcts(root_state, iterations=100):
    root = Node(root_state)

    for _ in range(iterations):
        node = select(root)
        if not node.state.is_terminal():
            node = expand(node)
        result = simulate(node.state)
        backpropagate(node, result)

    return root.best_child().state.value


# Testcase
initial_state = GameState(0)
best_move = mcts(initial_state, 100)
print("MCTS Best Move:", best_move)
