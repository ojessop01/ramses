import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2, read_hydro=False)

part = data['particle']
print('number of particles =', len(part['mass']))
data['data'] = {key: part[key] for key in ('mass', 'position_x', 'position_y', 'position_z',
                                           'velocity_x', 'velocity_y', 'velocity_z')}

fig, ax = plt.subplots(figsize=(6, 6))
ax.plot(part['position_x'], part['position_y'], ',', color='black')
ax.set_xlabel('x')
ax.set_ylabel('y')
fig.savefig('grafic-light-mpi.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'grafic-light-mpi', tolerance={'all': 1.0e-10})
