import numpy as np

n = 1000
pos = np.random.default_rng(1).uniform(0.0, 1.0, (3, n))


def write_record(f, content):
    size = np.int32(len(content)).tobytes()
    f.write(size+content+size)


with open('tracers.bin', 'wb') as f:
    write_record(f, np.int32(n).tobytes())
    write_record(f, np.float64(1.0e-3).tobytes())
    for x in pos:
        write_record(f, x.tobytes())
