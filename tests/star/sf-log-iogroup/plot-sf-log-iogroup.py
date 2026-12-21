import glob
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Read the log files of all processes
stars = []
for fname in sorted(glob.glob('output_00001/stars_00001.out?????')):
    with open(fname) as f:
        stars += [line.split() for line in f.readlines()[1:]]
print('number of stars in the log files =', len(stars))
data['data']['nstar_log'] = len(stars)

part = data['particle']
print('number of stars =', len(part['mass']))
for key in ('mass', 'position_x', 'position_y', 'position_z'):
    data['data']['star_'+key] = part[key]
r = np.sqrt(sum((part['position_'+c]-0.5)**2 for c in 'xyz'))
fig, ax = plt.subplots(figsize=(5, 4))
ax.hist(r, bins=40, color='black', histtype='step')
ax.set_xlabel('Radius')
ax.set_ylabel('Number of stars')
fig.savefig('sf-log-iogroup.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'sf-log-iogroup')
