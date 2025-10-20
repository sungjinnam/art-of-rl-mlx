def compute_returns(rewards: list[float], discount: float) -> float:
    """
    Given a list of reward signals and the discount rate, 
    compute discounted returns.

    Args:
        rewards: a list of rewards from an episode trajectory.
        discount: discount factor, a flot in [0, 1].

    Returns:
        return G_0 the discounted returns.
    """
    assert 0.0 <= discount <= 1.0
    G_t = 0.
    # compute G_0 by iterating from the end of the rewards list
    for r in rewards[::-1]:
        G_t = r + discount * G_t
    return G_t

if __name__ == "__main__":
    discount = 0.9
    cases = [
        [-1, -1, -1, 10],
        [-1, 10],
        [-1, 1, -1, -1, 10],
        [1] * 10000,
    ]

    for i, rewards in enumerate(cases):
        G = compute_returns(rewards, discount)
        print(f'Discounted return for case {i+1} is {G}')