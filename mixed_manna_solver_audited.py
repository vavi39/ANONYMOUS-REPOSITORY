from __future__ import annotations
from functools import lru_cache
from itertools import product
from typing import Iterable

# State per agent:
# (remaining_goods, remaining_chores, goods_slack, chores_slack,
#  mixed_slack, has_unallocated_good, has_allocated_chore)
AgentState = tuple[int, int, int, int, int, int, int]
State = tuple[AgentState, ...]


def terminal_ok(s: AgentState) -> bool:
    rg, rc, dg, dc, dm, p, q = s
    if rg or rc:
        raise ValueError('terminal_ok requires no remaining nonzero-valued items')
    return (dg + p >= 0 and dc + q >= 0 and dm + max(p, q) >= 0)


def canonicalize(state: Iterable[AgentState], sink_finished: bool = True) -> State | None:
    """Sort anonymous agent states; return None if a finished agent already fails."""
    out = []
    for s in state:
        rg, rc, dg, dc, dm, p, q = s
        if rg < 0 or rc < 0:
            raise ValueError('negative remaining count')
        if rg == 0 and rc == 0:
            if not terminal_ok(s):
                return None
            if sink_finished:
                s = (0, 0, 0, 0, 0, 1, 1)
        out.append(s)
    return tuple(sorted(out))


def legal_vectors(state: State):
    choices = []
    for rg, rc, *_ in state:
        vals = [0]
        if rg > 0:
            vals.append(1)
        if rc > 0:
            vals.append(-1)
        choices.append(tuple(vals))
    for v in product(*choices):
        if any(v):
            yield v


def transition(state: State, v: tuple[int, ...], recipient: int) -> State | None:
    if len(v) != len(state) or not (0 <= recipient < len(state)):
        raise ValueError('invalid move')
    nxt = []
    for i, (rg, rc, dg, dc, dm, p, q) in enumerate(state):
        vi = v[i]
        if vi == 1:
            if rg == 0:
                return None
            rg -= 1
            if i == recipient:
                dg += 1
                dm += 1
            else:
                p = 1
        elif vi == -1:
            if rc == 0:
                return None
            rc -= 1
            if i == recipient:
                dc -= 1
                dm -= 1
                q = 1
        elif vi != 0:
            raise ValueError('valuations must be ternary')
        nxt.append((rg, rc, dg, dc, dm, p, q))
    return canonicalize(nxt)


def forced_loss_by_potential(state: State) -> bool:
    """Sound early-loss tests from the proposed monotone potentials."""
    for rg, rc, dg, dc, dm, p, q in state:
        phi_g = dg + rg + p
        phi_m = dm + rg + max(p, q)
        if phi_g < 0 or phi_m < 0 or dc < -1:
            return True
    return False


def initial_state(G: tuple[int, ...], C: tuple[int, ...]) -> State:
    if len(G) != len(C) or len(G) == 0:
        raise ValueError('G and C must have same positive length')
    n = len(G)
    if any(x < 0 for x in G + C):
        raise ValueError('totals must be nonnegative')
    raw = []
    for g, c in zip(G, C):
        raw.append((g, c, (-g) // n, c // n, (c-g) // n, 0, 0))
    return canonicalize(raw)


class ExactGameSolver:
    def __init__(self, G: tuple[int, ...], C: tuple[int, ...], use_pruning: bool = True):
        self.G = tuple(G)
        self.C = tuple(C)
        if len(self.G) != len(self.C):
            raise ValueError('length mismatch')
        self.n = len(self.G)
        self.initial = initial_state(self.G, self.C)
        self.use_pruning = use_pruning
        self.moves_examined = 0
        self.transitions_examined = 0
        self.pruned = 0
        self.winning_response = {}
        self.adversary_witness = {}

    def solve(self):
        @lru_cache(maxsize=None)
        def win(state: State) -> bool:
            if state is None:
                return False
            if all(rg == 0 and rc == 0 for rg, rc, *_ in state):
                return True
            if self.use_pruning and forced_loss_by_potential(state):
                self.pruned += 1
                return False
            for v in legal_vectors(state):
                self.moves_examined += 1
                found = False
                # In this game, the algorithm may allocate the current item to any agent.
                for a in range(self.n):
                    self.transitions_examined += 1
                    nxt = transition(state, v, a)
                    if nxt is not None and win(nxt):
                        self.winning_response[(state, v)] = a
                        found = True
                        break
                if not found:
                    self.adversary_witness[state] = v
                    return False
            return True
        result = win(self.initial)
        self.states = win.cache_info().currsize
        self.cache_info = win.cache_info()
        return result

    def summary(self):
        return {
            'G': self.G,
            'C': self.C,
            'n': self.n,
            'result_algorithm_wins': self._result,
            'states': self.states,
            'adversary_moves_examined': self.moves_examined,
            'allocation_transitions_examined': self.transitions_examined,
            'potential_prunes': self.pruned,
            'cache_hits': self.cache_info.hits,
        }

    def run(self):
        self._result = self.solve()
        return self.summary()


def solve_profile(G, C, pruning=True):
    return ExactGameSolver(tuple(G), tuple(C), use_pruning=pruning).run()


if __name__ == '__main__':
    tests = [
        ((1, 1), (1, 1)),
        ((2, 2), (2, 2)),
        ((1, 1, 1), (1, 1, 1)),
        ((2, 2, 2), (2, 2, 2)),
        ((1, 1, 1, 1), (1, 1, 1, 1)),
        ((2, 2, 2, 2), (2, 2, 2, 2)),
    ]
    for G, C in tests:
        print(solve_profile(G, C))
