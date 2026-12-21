import os
import numpy as np

wavelength = np.linspace(100.0, 2000.0, 200)
ages = np.array([0.0, 1.0e6, 1.0e7, 1.0e8])


def write_record(f, content):
    size = np.int32(len(content)).tobytes()
    f.write(size+content+size)


os.makedirs('sed', exist_ok=True)
with open('sed/metallicity_bins.dat', 'w') as f:
    f.write('%8d\n%14.6e\n' % (1, 0.02))
with open('sed/age_bins.dat', 'w') as f:
    f.write('%8d\n' % len(ages))
    for age in ages:
        f.write('%14.6e\n' % age)
with open('sed/all_seds.dat', 'wb') as f:
    write_record(f, np.array([len(wavelength), len(ages)], np.int32).tobytes())
    write_record(f, wavelength.tobytes())
    for age in ages:
        write_record(f, np.full(len(wavelength), 1.4e-2).tobytes())
