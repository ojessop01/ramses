import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

first = visu_ramses.load_snapshot(1)
ratio = data['data']['pressure'].mean()/first['data']['pressure'].mean()
print('pressure at the end / pressure at the start =', ratio)

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(first['data']['x'], first['data']['pressure'], '.', color='red', label='start')
ax.plot(data['data']['x'], data['data']['pressure'], '.', color='black', label='end')
ax.set_xlabel('x')
ax.set_ylabel('Pressure')
ax.legend()
fig.savefig('neq-chem-no-cooling.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'neq-chem-no-cooling', tolerance={'all': 1.0e-10})
