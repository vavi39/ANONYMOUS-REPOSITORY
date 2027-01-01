"""Reproduce the finite-profile census reported in the manuscript."""
import csv
import itertools
import json
import platform
import sys
import time
from pathlib import Path

from mixed_manna_solver_audited import solve_profile
from bruteforce_reference import brute_force_reference

OUT = Path(__file__).resolve().parent / 'results'
OUT.mkdir(exist_ok=True)

summary = {
    'python_version': platform.python_version(),
    'platform': platform.platform(),
    'semantics': 'deterministic online algorithm versus adaptive adversary; exact known G_i,C_i; ternary valuations; simultaneous PROP1 on goods, chores, and mixed manna',
    'experiments': []
}

# Experiment 1: all total profiles for n <= 3, with each G_i,C_i in {0,1,2}.
start = time.perf_counter()
types = [(g, c) for g in range(3) for c in range(3)]
rows = []
mismatches = []
for n in (1, 2, 3):
    profiles = list(itertools.combinations_with_replacement(types, n))
    wins = 0
    for profile in profiles:
        G = tuple(x[0] for x in profile)
        C = tuple(x[1] for x in profile)
        result = solve_profile(G, C, pruning=True)
        reference, ref_stats = brute_force_reference(G, C)
        if result['result_algorithm_wins'] != reference:
            mismatches.append({'n': n, 'G': G, 'C': C, 'dp': result['result_algorithm_wins'], 'reference': reference})
        wins += int(result['result_algorithm_wins'])
        rows.append({'n': n, 'G': list(G), 'C': list(C), 'dp_wins': result['result_algorithm_wins'], 'reference_wins': reference, 'dp_states': result['states'], 'dp_moves': result['adversary_moves_examined']})
    summary['experiments'].append({'name': f'n={n}, per-agent G,C <= 2', 'profiles': len(profiles), 'winning_profiles': wins, 'losing_profiles': len(profiles)-wins})
summary['experiments'][0]['crosscheck_mismatches'] = len(mismatches)
summary['experiments'][0]['elapsed_seconds'] = round(time.perf_counter()-start, 6)

# Experiment 2: all four-agent profiles with each G_i,C_i in {0,1}; direct labelled oracle.
start = time.perf_counter()
types1 = [(g, c) for g in range(2) for c in range(2)]
profiles1 = list(itertools.combinations_with_replacement(types1, 4))
mis1 = []
for profile in profiles1:
    G = tuple(x[0] for x in profile)
    C = tuple(x[1] for x in profile)
    dp = solve_profile(G, C, pruning=True)
    ref, _ = brute_force_reference(G, C)
    if dp['result_algorithm_wins'] != ref:
        mis1.append({'G': G, 'C': C, 'dp': dp['result_algorithm_wins'], 'reference': ref})
summary['experiments'].append({'name': 'n=4, per-agent G,C <= 1; all profiles independently checked against labelled brute-force oracle', 'profiles': len(profiles1), 'winning_profiles': len(profiles1)-len(mis1), 'losing_profiles': len(mis1), 'crosscheck_mismatches': len(mis1), 'elapsed_seconds': round(time.perf_counter()-start, 6)})

# Experiment 3: exhaustive four-agent profile census with each G_i,C_i in {0,1,2}.
start = time.perf_counter()
types2 = [(g, c) for g in range(3) for c in range(3)]
profiles2 = list(itertools.combinations_with_replacement(types2, 4))
profile_rows = []
pruned_vs_unpruned = []
for profile in profiles2:
    G = tuple(x[0] for x in profile)
    C = tuple(x[1] for x in profile)
    pruned = solve_profile(G, C, pruning=True)
    unpruned = solve_profile(G, C, pruning=False)
    if pruned['result_algorithm_wins'] != unpruned['result_algorithm_wins']:
        pruned_vs_unpruned.append({'G': G, 'C': C, 'pruned': pruned['result_algorithm_wins'], 'unpruned': unpruned['result_algorithm_wins']})
    profile_rows.append({
        'G': ';'.join(map(str, G)),
        'C': ';'.join(map(str, C)),
        'algorithm_wins': pruned['result_algorithm_wins'],
        'states': pruned['states'],
        'adversary_moves_examined': pruned['adversary_moves_examined'],
        'allocation_transitions_examined': pruned['allocation_transitions_examined'],
        'potential_prunes': pruned['potential_prunes'],
        'cache_hits': pruned['cache_hits'],
        'unpruned_algorithm_wins': unpruned['result_algorithm_wins'],
    })

csv_path = OUT / 'n4_profiles_bound2.csv'
with csv_path.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=list(profile_rows[0].keys()))
    writer.writeheader()
    writer.writerows(profile_rows)

max_state_row = max(profile_rows, key=lambda r: r['states'])
summary['experiments'].append({
    'name': 'n=4, per-agent G,C <= 2; all profiles modulo agent relabelling',
    'profiles': len(profiles2),
    'winning_profiles': sum(r['algorithm_wins'] for r in profile_rows),
    'losing_profiles': sum(not r['algorithm_wins'] for r in profile_rows),
    'total_canonical_states_visited': sum(r['states'] for r in profile_rows),
    'maximum_states_one_profile': max_state_row['states'],
    'maximum_state_profile_G': max_state_row['G'],
    'maximum_state_profile_C': max_state_row['C'],
    'adversary_moves_examined': sum(r['adversary_moves_examined'] for r in profile_rows),
    'allocation_transitions_examined': sum(r['allocation_transitions_examined'] for r in profile_rows),
    'potential_prune_events': sum(r['potential_prunes'] for r in profile_rows),
    'pruned_vs_unpruned_outcome_mismatches': len(pruned_vs_unpruned),
    'elapsed_seconds': round(time.perf_counter()-start, 6),
})

# Experiment 4: independent labelled full-state checks on six selected B=2 profiles.
selected = [
    ((2,2,2,2),(2,2,2,2)),
    ((2,2,1,1),(2,1,2,1)),
    ((2,0,2,0),(0,2,0,2)),
    ((2,1,0,2),(0,2,1,1)),
    ((0,0,2,2),(2,2,0,0)),
    ((1,2,0,1),(2,0,1,2)),
]
start = time.perf_counter()
mis_selected = []
for G, C in selected:
    dp = solve_profile(G, C, pruning=False)
    ref, _ = brute_force_reference(G, C)
    if dp['result_algorithm_wins'] != ref:
        mis_selected.append({'G': G, 'C': C, 'dp': dp['result_algorithm_wins'], 'reference': ref})
summary['experiments'].append({'name': 'six selected n=4 profiles with per-agent G,C <= 2; independent labelled full-state oracle', 'profiles': len(selected), 'crosscheck_mismatches': len(mis_selected), 'elapsed_seconds': round(time.perf_counter()-start, 6)})

summary['all_crosscheck_mismatches'] = len(mismatches) + len(mis1) + len(pruned_vs_unpruned) + len(mis_selected)
summary['interpretation'] = 'These computations certify only the listed finite profile ranges and do not settle the unrestricted n=4 question or general real-valued valuations.'

(OUT / 'results_summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
(OUT / 'experiment_log.txt').write_text(
    'Exact finite-state census for ternary simultaneous PROP1\n'
    + json.dumps(summary, indent=2)
    + '\n', encoding='utf-8')

print(json.dumps(summary, indent=2))
print(f'Wrote: {csv_path}')
