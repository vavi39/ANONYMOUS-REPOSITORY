"""Independent labelled-state oracle.

This implementation stores remaining counts and allocated goods/chores directly.
It intentionally uses no slack variables, no symmetry sorting, no pruning, and no sink.
"""
from functools import lru_cache
from itertools import product


def brute_force_reference(G, C):
    G = tuple(G)
    C = tuple(C)
    if len(G) != len(C) or not G:
        raise ValueError('G and C must have the same positive length')
    if any(x < 0 for x in G + C):
        raise ValueError('totals must be nonnegative')
    n = len(G)
    # Per agent: (remaining goods, remaining chores, allocated goods,
    # allocated chores, has unallocated good, has received chore).
    initial = tuple((G[i], C[i], 0, 0, 0, 0) for i in range(n))
    stats = {'states': 0, 'adversary_moves': 0, 'allocation_transitions': 0}

    def terminal_ok(i, a):
        rg, rc, ug, uc, p, q = a
        return (
            n * (ug + p) >= G[i]
            and n * (uc - q) <= C[i]
            and n * (ug - uc + max(p, q)) >= G[i] - C[i]
        )

    @lru_cache(maxsize=None)
    def win(state):
        stats['states'] += 1

        # A finished agent cannot receive another nonzero-valued item.
        for i, agent in enumerate(state):
            if agent[0] == 0 and agent[1] == 0 and not terminal_ok(i, agent):
                return False

        if all(a[0] == 0 and a[1] == 0 for a in state):
            return True

        choices = []
        for rg, rc, *_ in state:
            vals = [0]
            if rg > 0:
                vals.append(1)
            if rc > 0:
                vals.append(-1)
            choices.append(tuple(vals))

        for v in product(*choices):
            if not any(v):
                continue
            stats['adversary_moves'] += 1
            algorithm_can_respond = False
            for recipient in range(n):
                stats['allocation_transitions'] += 1
                nxt = []
                for i, (rg, rc, ug, uc, p, q) in enumerate(state):
                    z = v[i]
                    if z == 1:
                        rg -= 1
                        if recipient == i:
                            ug += 1
                        else:
                            p = 1
                    elif z == -1:
                        rc -= 1
                        if recipient == i:
                            uc += 1
                            q = 1
                    if rg < 0 or rc < 0:
                        raise AssertionError('generated an inadmissible move')
                    nxt.append((rg, rc, ug, uc, p, q))
                nxt = tuple(nxt)
                if win(nxt):
                    algorithm_can_respond = True
                    break
            if not algorithm_can_respond:
                return False
        return True

    result = win(initial)
    stats['cache_entries'] = win.cache_info().currsize
    stats['cache_hits'] = win.cache_info().hits
    return result, stats


if __name__ == '__main__':
    for G, C in [
        ((1, 1), (1, 1)),
        ((2, 2, 2), (2, 2, 2)),
        ((1, 1, 1, 1), (1, 1, 1, 1)),
    ]:
        print(G, C, brute_force_reference(G, C))
