import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import visu_ramses

# Load RAMSES output
data = visu_ramses.load_snapshot(2)

order = data['data']['x'].argsort()
x = data['data']['x'][order]
scalar = data['data']['scalar_00'][order]
exact = 1.0+0.5*np.sin(2.0*np.pi*x)
print('mean error on the scalar =', np.abs(scalar-exact).mean())

fig, ax = plt.subplots(figsize=(6, 4))
ax.plot(x, scalar, 'o', color='black', markerfacecolor='none')
ax.plot(x, exact, color='red')
ax.set_xlabel('x')
ax.set_ylabel('scalar')
fig.savefig('advect-scalar.pdf', bbox_inches='tight')

# Check results against reference solution
visu_ramses.check_solution(data['data'], 'advect-scalar')
