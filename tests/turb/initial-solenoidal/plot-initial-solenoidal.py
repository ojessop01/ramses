import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(1)

# Fraction of the power in compressive modes, set to zero if at round-off level
n = 64
vel = np.zeros([3, n, n, n])
pos = [(data['data'][c]/data['data']['boxlen']*n).astype(int) for c in 'xyz']
for i, c in enumerate('xyz'):
    vel[i][pos[0], pos[1], pos[2]] = data['data']['velocity_'+c]
velk = np.fft.fftn(vel, axes=(1, 2, 3))
k = np.fft.fftfreq(n, 1.0/n)
k = np.array(np.meshgrid(k, k, k, indexing='ij'))
k2 = np.maximum((k**2).sum(axis=0), 1.0)
comp = np.abs((k*velk).sum(axis=0))**2/k2
frac = comp.sum()/(np.abs(velk)**2).sum()
print('fraction of compressive power =', frac)
data['data']['compressive_fraction'] = np.array([0.0 if frac < 1.0e-20 else frac])

fig, ax = plt.subplots(figsize=(6, 5))
im = ax.imshow(vel[0][:, :, n//2].T, origin='lower')
fig.colorbar(im, ax=ax, label='velocity x')
fig.savefig('initial-solenoidal.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'initial-solenoidal')
