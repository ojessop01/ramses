import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

# Divergence of B in units of |B|/dx, set to zero if at round-off level
divb = sum(data['data']['B_'+c+'_right']-data['data']['B_'+c+'_left'] for c in 'xyz')
b = np.sqrt(sum((0.5*(data['data']['B_'+c+'_right']+data['data']['B_'+c+'_left']))**2 for c in 'xyz'))
divb = np.abs(divb)/b
print('max |div B| dx/|B| =', divb.max())
data['data']['divb'] = np.where(divb < 1.0e-12, 0.0, divb)

r = np.sqrt(sum((data['data'][c]-0.5)**2 for c in 'xyz'))
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
ax[0].plot(r, b, '.', color='black')
ax[0].set_ylabel('|B|')
ax[1].semilogy(r, divb+1.0e-17, '.', color='black')
ax[1].set_ylabel('|div B| dx/|B|')
for a in ax:
    a.set_xlabel('Radius')
fig.savefig('resistive-amr.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'resistive-amr')
