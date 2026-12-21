import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Read the photon group properties
props = {}
with open('output_00002/info_rt_00002.txt') as f:
    for line in f:
        for key in ('egy', 'csn', 'cse'):
            if line.strip().startswith(key):
                props[key] = float(line.split('=')[1].split()[0])
print('photon group properties:', props)
for key in props:
    data['data']['group_'+key] = props[key]

fig, ax = plt.subplots(figsize=(6, 4))
ax.hist(data['data']['scalar_00'], bins=30, color='black', histtype='step')
ax.set_xlabel('Ionised fraction')
ax.set_ylabel('Number of cells')
fig.savefig('uv-background.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'uv-background', tolerance={'all': 1.0e-10})
