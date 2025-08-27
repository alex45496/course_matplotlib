# GridSpec - предоставляет возможность компоновать подграфики в различных конфигурациях

from matplotlib.gridspec import GridSpec
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-np.pi, np.pi, 30)
y1 = np.sin(x)
y2 = 0.5 * np.sin(x)
y3 = 2 * np.sin(x)

fig = plt.figure(figsize=(10, 5))

widths = [3, 2, 1]
heights = [1, 2, 3]

gs = GridSpec(nrows=3, ncols=3, figure=fig, width_ratios=widths, height_ratios=heights)

ax1 = fig.add_subplot(gs[0, 0])
ax1.plot(x, y1, 'y')
ax2 = fig.add_subplot(gs[1, 1])
ax2.plot(x, y2, 'g')
ax3 = fig.add_subplot(gs[2, 2])
ax3.plot(x, y3, 'm')

plt.tight_layout()
plt.show()