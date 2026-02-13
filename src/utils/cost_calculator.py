def calculate_cost(tokens: int, cost_per_1k: float):
    cost = (tokens / 1000) * cost_per_1k
    return f"{cost:.6f}"
