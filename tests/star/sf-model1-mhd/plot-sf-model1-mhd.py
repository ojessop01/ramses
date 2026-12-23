import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

part = data['particle']
print('number of stars =', len(part['mass']))
for key in ('mass', 'position_x', 'position_y', 'position_z'):
    data['data']['star_'+key] = part[key]
r = np.sqrt(sum((part['position_'+c]-0.5)**2 for c in 'xyz'))
fig, ax = plt.subplots(figsize=(5, 4))
ax.hist(r, bins=40, color='black', histtype='step')
ax.set_xlabel('Radius')
ax.set_ylabel('Number of stars')
fig.savefig('sf-model1-mhd.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'sf-model1-mhd')
