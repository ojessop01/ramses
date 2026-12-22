import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(1)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(data['data']['x'], data['data']['density'], '.', color='black')
ax.set_xlabel('x')
ax.set_ylabel('Density')
fig.savefig('walltime-no-foutput.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'walltime-no-foutput')
