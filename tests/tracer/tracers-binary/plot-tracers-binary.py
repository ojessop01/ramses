import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

part = data['particle']
ids = np.sort(part['identity'])
print('number of tracers =', len(ids), ' ids from', ids[0], 'to', ids[-1], ' families', np.unique(part['family']))
data['data']['tracer_id'] = ids
data['data']['tracer_family'] = part['family']

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(part['position_x'], part['position_y'], '.', color='black')
ax.set_xlabel('x')
ax.set_ylabel('y')
fig.savefig('tracers-binary.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'tracers-binary')
