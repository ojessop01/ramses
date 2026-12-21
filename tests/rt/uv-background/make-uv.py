"""Uniform grafic initial conditions with gas, and a UV spectrum that does not depend on redshift."""
import os
import numpy as np


def write_record(f, content):
    size = np.int32(len(content)).tobytes()
    f.write(size+content+size)


n = 16
header = np.int32([n, n, n]).tobytes()+np.float32([1.0, 0.0, 0.0, 0.0, 0.1, 0.3, 0.7, 70.0]).tobytes()
os.makedirs('ic_16', exist_ok=True)
for name in ('deltab', 'velcx', 'velcy', 'velcz', 'velbx', 'velby', 'velbz'):
    with open('ic_16/ic_'+name, 'wb') as f:
        write_record(f, header)
        for i in range(n):
            write_record(f, np.zeros(n*n, np.float32).tobytes())

redshift = np.linspace(0.0, 10.0, 11)
wavelength = np.linspace(50.0, 2000.0, 400)
with open('uv.dat', 'wb') as f:
    write_record(f, np.int32(len(redshift)).tobytes())
    write_record(f, redshift.tobytes())
    write_record(f, np.int32(len(wavelength)).tobytes())
    write_record(f, wavelength.tobytes())
    write_record(f, np.full((len(redshift), len(wavelength)), 1.0).tobytes())
