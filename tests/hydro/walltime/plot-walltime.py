import glob
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

noutput = len(glob.glob('output_*'))
print('number of outputs =', noutput)
data['data']['noutput'] = noutput

order = data['data']['x'].argsort()
x = data['data']['x'][order]
fig, ax = plt.subplots(1, 3, figsize=(14, 4))
for a, key in zip(ax, ('density', 'pressure', 'velocity_x')):
    a.plot(x, data['data'][key][order], '.', color='black')
    a.set_xlabel('x')
    a.set_ylabel(key.replace('_', ' '))
fig.savefig('walltime.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'walltime')
