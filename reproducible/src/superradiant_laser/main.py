"""Generate a reproducible resonant laser scan; see docs/model.md."""
import argparse
from dataclasses import asdict
import csv
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import numpy as np
from .model import SR87_PARAMS
from .solver import solve_steady_state, compute_linewidth_metrics, scan_w

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('results/demo'))
    parser.add_argument('--quick', action='store_true', help='40 x 40 landscapes instead of 180 x 180')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    # Choose the noninteractive backend before loading the figure functions.
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from .plotting import plot_power_landscape, plot_linewidth_landscape, plot_linewidth_cut
    params = SR87_PARAMS
    atoms = 1_000_000
    pump = params.w_max(atoms)/2
    state = solve_steady_state(params, pump, atoms)
    record = {'model': 'resonant second-order cumulant closure', 'parameters': asdict(params),
              'N': atoms, 'w_s_inverse': pump, 'state': state,
              'spectrum': compute_linewidth_metrics(params, pump, atoms, state['s_z']),
              'python': platform.python_version(),
              'versions': {name: importlib.metadata.version(name) for name in ('numpy','matplotlib')},
              'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(__file__).parent.glob('*.py')},
              'landscape_points_per_axis': 40 if args.quick else 180}
    (args.output/'reference.json').write_text(json.dumps(record, indent=2, allow_nan=False)+'\n')
    pumps = np.logspace(-3, 5, 500)
    data = scan_w(params, atoms, pumps)
    with (args.output/'pump_scan.csv').open('w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(['w_s_inverse', *data])
        writer.writerows(zip(pumps, *data.values()))
    size = record['landscape_points_per_axis']
    for function, name in [(plot_power_landscape,'power'), (plot_linewidth_landscape,'decay_rate')]:
        fig, _ = function(nw=size, nN=size, savepath=args.output/f'{name}.png')
        plt.close(fig)
    fig, _ = plot_linewidth_cut(savepath=args.output/'decay_rate_cut.png')
    plt.close(fig)
    print(json.dumps({'output': str(args.output), 'power_W': state['power'], **record['spectrum']}, indent=2))

if __name__ == '__main__':
    main()
