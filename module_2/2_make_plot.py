# 2.2. Строим графики

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = np.linspace(-np.pi, np.pi, 20)
cos_x = np.cos(x)
sin_x = np.sin(x)

fig = plt.figure(figsize=(7, 5))
ax = fig.add_axes([0, 0, 1, 1])

ax1 = ax.plot(x, cos_x)
ax2 = ax.plot(x, sin_x)

plt.show()

# matplotlib.pyplot.plot()
# matplotlib.axes.Axes.plot()
