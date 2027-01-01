import itertools
import unittest

from mixed_manna_solver_audited import (
    ExactGameSolver,
    initial_state,
    solve_profile,
    terminal_ok,
    transition,
)
from bruteforce_reference import brute_force_reference


class ExactStateSolverTests(unittest.TestCase):
    def test_initial_slacks_are_integer_targets(self):
        G = (2, 1, 0)
        C = (1, 2, 0)
        n = 3
        s = initial_state(G, C)
        expected = []
        for g, c in zip(G, C):
            expected.append((0, 0, 0, 0, 0, 1, 1) if g == 0 and c == 0 else (g, c, (-g) // n, c // n, (c - g) // n, 0, 0))
        self.assertEqual(s, tuple(sorted(expected)))

    def test_single_agent_good_then_chore_transition(self):
        s = initial_state((1,), (1,))
        after_good = transition(s, (1,), 0)
        self.assertIsNotNone(after_good)
        self.assertEqual(after_good, ((0, 1, 0, 1, 1, 0, 0),))
        after_chore = transition(after_good, (-1,), 0)
        self.assertIsNotNone(after_chore)
        self.assertEqual(after_chore, ((0, 0, 0, 0, 0, 1, 1),))
        self.assertTrue(terminal_ok(after_chore[0]))

    def test_finished_agent_fails_irrevocably(self):
        # For two agents, this agent has no remaining goods/chores but has missed
        # its one-item correction on goods and fails the goods PROP1 condition.
        state = ((0, 0, -1, 0, 0, 0, 0), (1, 0, -1, 0, 0, 0, 0))
        result = transition(state, (0, 1), 1)
        self.assertIsNone(result)

    def test_all_n_le_3_profiles_bounded_by_two_match_labelled_oracle(self):
        types = [(g, c) for g in range(3) for c in range(3)]
        checked = 0
        for n in (1, 2, 3):
            for profile in itertools.combinations_with_replacement(types, n):
                G = tuple(x[0] for x in profile)
                C = tuple(x[1] for x in profile)
                fast = solve_profile(G, C, pruning=True)['result_algorithm_wins']
                reference, _ = brute_force_reference(G, C)
                self.assertEqual(fast, reference, msg=(G, C))
                checked += 1
        self.assertEqual(checked, 219)

    def test_all_four_agent_profiles_with_totals_at_most_one(self):
        types = [(g, c) for g in range(2) for c in range(2)]
        checked = 0
        for profile in itertools.combinations_with_replacement(types, 4):
            G = tuple(x[0] for x in profile)
            C = tuple(x[1] for x in profile)
            fast = solve_profile(G, C, pruning=True)['result_algorithm_wins']
            reference, _ = brute_force_reference(G, C)
            self.assertEqual(fast, reference, msg=(G, C))
            checked += 1
        self.assertEqual(checked, 35)

    def test_pruning_agrees_with_unpruned_on_selected_profiles(self):
        profiles = [
            ((1, 1, 1), (1, 1, 1)),
            ((2, 2, 2), (2, 2, 2)),
            ((1, 0, 2, 1), (0, 1, 1, 2)),
            ((2, 2, 2, 2), (2, 2, 2, 2)),
            ((2, 2, 1, 1), (2, 1, 2, 1)),
        ]
        for G, C in profiles:
            pruned = solve_profile(G, C, pruning=True)['result_algorithm_wins']
            unpruned = solve_profile(G, C, pruning=False)['result_algorithm_wins']
            self.assertEqual(pruned, unpruned, msg=(G, C))


if __name__ == '__main__':
    unittest.main(verbosity=2)
