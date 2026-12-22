import numpy as np

# Uniform particles, and most of the mass of the domain decomposition in one grid
rng = np.random.default_rng(1)
pos = rng.uniform(0.01, 0.115, (20000, 3))
data = np.hstack([pos, np.zeros((20000, 3)), np.full((20000, 1), 1.0e-6)])
np.savetxt('ic_part', data, fmt='%.6e')
