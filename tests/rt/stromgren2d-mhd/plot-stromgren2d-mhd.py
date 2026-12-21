import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for a, key in zip(ax, ('pressure', 'scalar_00')):
    im = a.scatter(data['data']['x'], data['data']['y'], c=data['data'][key], s=4, marker='s')
    a.set_xlabel('x')
    a.set_ylabel('y')
    fig.colorbar(im, ax=a, label=key.replace('_', ' '))
fig.savefig('stromgren2d-mhd.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'stromgren2d-mhd')
