import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses
from scipy.io import FortranFile

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Number of grids of level 3 owned by each process
ngrids = []
for icpu in range(1, 3):
    with FortranFile('output_00002/amr_00002.out%05d' % icpu) as f:
        for i in range(21):
            f.read_record('b')
        # numbl(1:ncpu,1:nlevelmax)
        numbl = f.read_ints('i4').reshape((3, 2))
        ngrids.append(numbl[2, icpu-1])
print('Number of grids of each process:', ngrids)
data['data']['grids_per_process'] = np.array(ngrids, dtype=float)

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar([1, 2], ngrids, color='black')
ax.set_xticks([1, 2])
ax.set_xlabel('Process')
ax.set_ylabel('Number of grids')
fig.savefig('load-balance.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'load-balance')
