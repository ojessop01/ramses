"""Write 32^3 grafic files: Zel'dovich velocities of a random field with P(k) ~ k^-2."""
import os
import sys
import numpy as np

n, dx, aexp, omega_m, omega_l, h0, rms = 32, 1.0, 0.02, 0.3, 0.7, 70.0, 0.3
out = sys.argv[1]
os.makedirs(out, exist_ok=True)

k = 2.0*np.pi*np.fft.fftfreq(n, d=dx)
k = np.array(np.meshgrid(k, k, k, indexing='ij'))
k2 = (k**2).sum(axis=0)
k2[0, 0, 0] = 1.0
delta_k = np.fft.fftn(np.random.default_rng(320).standard_normal((n, n, n)))/np.sqrt(k2)
delta_k[0, 0, 0] = 0.0
delta_k *= rms/np.fft.ifftn(delta_k).real.std()
hubble = h0*np.sqrt(omega_m/aexp**3+omega_l)
growth = (omega_m/aexp**3/(omega_m/aexp**3+omega_l))**0.55

fields = {'ic_d': np.fft.ifftn(delta_k).real}
for i, c in enumerate('xyz'):
    fields['ic_velc'+c] = np.fft.ifftn(1j*k[i]/k2*delta_k).real*aexp*hubble*growth


def write_record(f, content):
    size = np.int32(len(content)).tobytes()
    f.write(size+content+size)


for name, field in fields.items():
    with open(os.path.join(out, name), 'wb') as f:
        header = np.array([dx, 0.0, 0.0, 0.0, aexp, omega_m, omega_l, h0], np.float32)
        write_record(f, np.array([n, n, n], np.int32).tobytes()+header.tobytes())
        for i in range(n):
            write_record(f, field[:, :, i].astype(np.float32).tobytes(order='F'))
