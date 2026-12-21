import glob
import os
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Move the files of all groups to the main directory, where load_snapshot looks for them
for fname in glob.glob('output_?????/group_?????/*'):
    output = fname.split('/')[0]
    os.rename(fname, os.path.join(output, os.path.basename(fname)))

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

order = data['data']['x'].argsort()
x = data['data']['x'][order]
fig, ax = plt.subplots(1, 3, figsize=(14, 4))
for a, key in zip(ax, ('density', 'pressure', 'velocity_x')):
    a.plot(x, data['data'][key][order], '.', color='black')
    a.set_xlabel('x')
    a.set_ylabel(key.replace('_', ' '))
fig.savefig('output-groups.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'output-groups')
