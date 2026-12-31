"""Run the optional PR 93 orbit checks and collect deterministic output."""
from pathlib import Path
import subprocess
import sys

checks = (
    'verify_six_norm_returns', 'verify_twin_gap_two', 'verify_tail_patterns',
    'verify_gap_two_returns', 'verify_reused_primes', 'verify_correction_transfer',
    'verify_single_flip', 'verify_orbit_translation', 'orbit64', 'orbit_sample',
    'verify_dyadic_corrections', 'verify_dyadic_prime_link', 'verify_dyadic_levels',
    'verify_ruler_extension', 'verify_ruler_isogeny',
    'verify_primitive_window', 'verify_prime_cancellation', 'verify_tail_recurrence',
    'verify_gap_two_loop', 'verify_phase_tracking', 'verify_vertical_observer',
    'verify_nine_flow', 'verify_boundary_reciprocity', 'verify_period_six_match',
    'verify_five_cutoff',
)

if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    for name in checks:
        print(f'=== {name}.py ===', flush=True)
        script = Path(__file__).with_name(name+'.py')
        subprocess.run([sys.executable, '-B', str(script)], check=True)
    print('All orbit checks passed.')
