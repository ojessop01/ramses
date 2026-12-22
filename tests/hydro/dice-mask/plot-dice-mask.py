import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(1)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(data['data']['x'], data['data']['scalar_00'], '.', color='black')
ax.set_xlabel('x')
ax.set_ylabel('Mask')
fig.savefig('dice-mask.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'dice-mask')
