# 2.5 2.6 subplots()

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 10, 5)
y1 = x**2
y2 = x**3
y3 = x**0.5
y4 = np.sin(x**2)


fig, ax = plt.subplots(2, 2, figsize=(10, 5))

ax[0, 0].plot(x, y1, 'r')
ax[0, 1].plot(x, y2, 'b')
ax[1, 0].plot(x, y3, 'g')
ax[1, 1].plot(x, y4, 'c')

ax[0, 0].set_title('y1')
ax[0, 1].set_title('y2')
ax[1, 0].set_title('y3')
ax[1, 1].set_title('y4')

fig.suptitle('Графики')

plt.tight_layout()
plt.show()