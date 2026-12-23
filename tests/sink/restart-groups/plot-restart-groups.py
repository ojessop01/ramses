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
data = visu_ramses.load_snapshot(3)

for key in ('msink', 'x', 'y', 'z', 'vx', 'vy', 'vz'):
    data['data']['sink_'+key] = np.asarray(data['sinks'][key])
    print(key, data['sinks'][key])

print('number of stellar objects =', data['stellars']['nstellars'])
data['data']['nstellars'] = data['stellars']['nstellars']

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.scatter(data['data']['x'], data['data']['y'], c=data['data']['density'], s=4)
ax.plot(data['sinks']['x'], data['sinks']['y'], 'x', color='red')
ax.set_xlabel('x')
ax.set_ylabel('y')
fig.colorbar(im, ax=ax, label='density')
fig.savefig('restart-groups.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'restart-groups')
