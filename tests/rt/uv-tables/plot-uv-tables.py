import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Read the table: redshift, flux, energy and two cross sections per ion
table = np.loadtxt('UVtable1.list', skiprows=1)
print('size of the table:', table.shape)
for i, key in enumerate(('redshift', 'flux', 'egy', 'csn', 'cse')):
    data['data']['table_'+key] = table[:, i]

fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(data['data']['scalar_00'], bins=30, color='black', histtype='step')
ax.set_xlabel('Ionised fraction')
ax.set_ylabel('Number of cells')
fig.savefig('uv-tables.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'uv-tables', tolerance={'all': 1.0e-10})
