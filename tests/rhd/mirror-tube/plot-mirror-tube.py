import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Difference between the solution and its mirror image, set to zero if at round-off level
x = data['data']['x']
order = x.argsort()
for key in ('density', 'pressure', 'velocity_y'):
    val = data['data'][key][order]
    diff = np.abs(val-np.interp(1.0-x[order], x[order], val))
    print('max asymmetry in', key, '=', diff.max())
    data['data'][key+'_asymmetry'] = np.where(diff < 1.0e-9, 0.0, diff)

order = data['data']['x'].argsort()
x = data['data']['x'][order]
fig, ax = plt.subplots(1, 3, figsize=(14, 4))
for a, key in zip(ax, ('density', 'pressure', 'velocity_x')):
    a.plot(x, data['data'][key][order], '.', color='black')
    a.set_xlabel('x')
    a.set_ylabel(key.replace('_', ' '))
fig.savefig('mirror-tube.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'mirror-tube')
