import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

order = data['data']['x'].argsort()
x = data['data']['x'][order]
fig, ax = plt.subplots(1, 3, figsize=(14, 4))
for a, key in zip(ax, ('density', 'pressure', 'scalar_00')):
    a.plot(x, data['data'][key][order], '.', color='black')
    a.set_xlabel('x')
    a.set_ylabel(key.replace('_', ' '))
fig.savefig('restart-scalar.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'restart-scalar', min_variance=1.0e-10, tolerance={'all': 1.0e-10})
