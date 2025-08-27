# 2.3 Легенда, линии сетки и цвет фона

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = np.linspace(-np.pi, np.pi, 20)
cos_x = np.cos(x)
sin_x = np.sin(x)


fig = plt.figure(figsize=(7,5))
ax = fig.add_axes([0, 0, 1, 1])

ax1 = ax.plot(x, cos_x)
ax2 = ax.plot(x, sin_x)

ax.legend(labels=['cos(x)', 'sin(x)'], loc='upper left', facecolor='lightgrey', edgecolor='red')
# ax.legend(labels=['cos(x)', 'sin(x)'], loc='upper left', labelcolor='red', fontsize=15)

# См. модуль 1 файл 12_plt_legend

plt.show()
