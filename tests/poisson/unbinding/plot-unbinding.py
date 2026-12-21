import glob
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2, read_hydro=False)

# Read the halo catalogue of the last output
halos = []
for fname in sorted(glob.glob('output_00002/halo_00002.txt*')):
    with open(fname) as fh:
        halos += [line.split() for line in fh.readlines()[1:]]
halos = np.array(halos, dtype=float)
print('number of halos =', len(halos))
data['data'] = {'halo_mass': halos[:, 6], 'halo_x': halos[:, 2], 'halo_y': halos[:, 3], 'halo_z': halos[:, 4],
                'nhalos': len(halos)}

part = data['particle']
fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(part['position_x'], part['position_y'], ',', color='grey')
ax.scatter(halos[:, 2], halos[:, 3], s=300*halos[:, 6]**(1.0/3.0), facecolor='none', edgecolor='red')
ax.set_xlabel('x')
ax.set_ylabel('y')
fig.savefig('unbinding.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'unbinding', tolerance={'all': 1.0e-10})
