import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

x = data['data']['x']-0.5
y = data['data']['y']-0.5
z = data['data']['z']-0.5
r = np.sqrt(x**2+y**2+z**2)

fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(r, data['data']['density'], '.', color='black')
ax[0].set_ylabel('Density')
ax[1].plot(r, data['data']['pressure'], '.', color='black')
ax[1].set_ylabel('Pressure')
for a in ax:
    a.set_xlabel('Radius')
fig.savefig('cg-uniform.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'cg-uniform')
