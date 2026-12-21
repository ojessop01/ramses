import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2, read_grav=True)

# Potential on the grid
n = 16
phi = np.zeros([n, n, n])
i, j, k = [(data['data'][c]*n).astype(int) for c in 'xyz']
phi[i, j, k] = data['data']['phi']

# CIC interpolation at the position of the particles
part = data['particle']
pos = np.array([part['position_'+c] for c in 'xyz'])*n-0.5
left = np.floor(pos).astype(int)
right_weight = pos-left
phi_cic = np.zeros(pos.shape[1])
for corner in np.ndindex(2, 2, 2):
    weight = np.ones(pos.shape[1])
    for d in range(3):
        weight *= right_weight[d] if corner[d] else 1.0-right_weight[d]
    phi_cic += weight*phi[tuple((left[d]+corner[d]) % n for d in range(3))]

error = np.abs(part['potential']-phi_cic).max()/phi.std()
print('max error on the particle potential =', error)
data['data']['potential_error'] = np.array([0.0 if error < 1.0e-2 else error])

fig, ax = plt.subplots(figsize=(5, 5))
ax.plot(phi_cic, part['potential'], '.', color='black')
ax.plot(phi_cic, phi_cic, color='red')
ax.set_xlabel('Potential of the cells (CIC)')
ax.set_ylabel('Potential of the particles')
fig.savefig('particle-potential.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'particle-potential', tolerance={'all': 1.0e-10})
