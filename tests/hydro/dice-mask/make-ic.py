import struct
import numpy as np

# Gadget1 file with gas (type 0) and dark matter (type 1) particles
rng = np.random.default_rng(3)
ngas, ndm = 4000, 2000
n = ngas + ndm
pos = rng.uniform(-0.45, 0.45, (n, 3)).astype('f4')
vel = np.zeros((n, 3), dtype='f4')
ids = np.arange(1, n+1, dtype='i4')
u = np.ones(ngas, dtype='f4')
mass = np.full(n, 1.0/n, dtype='f4')

npart = [ngas, ndm, 0, 0, 0, 0]
header = struct.pack('6i6d2d2i6i2i4d2i', *npart, *[0.0]*6, 0.0, 0.0, 0, 0, *npart,
                     0, 1, 1.0, 0.3, 0.7, 0.7, 0, 0)
header += bytes(256 - len(header))
with open('ic.gad', 'wb') as f:
    for block in [header] + [a.tobytes() for a in (pos, vel, ids, u, mass)]:
        size = struct.pack('i', len(block))
        f.write(size + block + size)
