import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

for key in ('msink', 'x', 'y', 'z', 'vx', 'vy', 'vz'):
    data['data']['sink_'+key] = np.asarray(data['sinks'][key])
    print(key, data['sinks'][key])

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.scatter(data['data']['x'], data['data']['y'], c=data['data']['density'], s=4)
ax.plot(data['sinks']['x'], data['sinks']['y'], 'x', color='red')
ax.set_xlabel('x')
ax.set_ylabel('y')
fig.colorbar(im, ax=ax, label='density')
fig.savefig('restart-iogroup.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'restart-iogroup')
