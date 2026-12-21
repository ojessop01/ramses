import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# There is one star particle per cell and per time step, with a mass of N*m_star
mass = data['particle']['mass']/1.0e-7
print('mean number of stars per particle =', mass.mean())
data['data']['star_mass'] = data['particle']['mass']

fig, ax = plt.subplots(figsize=(5, 4))
ax.hist(mass, bins=40, color='black', histtype='step')
ax.set_xlabel('Particle mass / m_star')
ax.set_ylabel('Number of particles')
fig.savefig('sf-many-stars.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'sf-many-stars')
