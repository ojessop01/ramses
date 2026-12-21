import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

print('number of stars =', len(data['particle']['mass']))
print('ionised fraction, min and max =', data['data']['scalar_00'].min(), data['data']['scalar_00'].max())
print('number of cells with an ionised fraction above 0.5 =', (data['data']['scalar_00'] > 0.5).sum())

fig, ax = plt.subplots(figsize=(6, 4))
ax.loglog(data['data']['scalar_00']+1.0e-10, data['data']['pressure']/data['data']['density'], '.', color='black')
ax.set_xlabel('Ionised fraction')
ax.set_ylabel('Pressure / density')
fig.savefig('sed-single-metallicity.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'sed-single-metallicity')
