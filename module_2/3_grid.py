# 2.3 Легенда, линии сетки и цвет фона

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = np.linspace(-np.pi, np.pi, 20)
cos_x = np.cos(x)
sin_x = np.sin(x)

# Первый вариант:
# fig = plt.figure(figsize=(10, 5))
# ax = fig.add_axes([0, 0, 1, 1])

# Второй вариант:
fig, ax = plt.subplots(figsize=(10, 5))

ax1 = ax.plot(x, cos_x, marker='o', c='c', linewidth=2)
ax2 = ax.plot(x, sin_x, marker='*', c='r', linewidth=2)

ax.legend(labels=['cos(x)', 'sin(x)'])

# Цвет сетки
ax.grid(color='blue')

# Фон осей
ax.set_facecolor(color='#FAF7E3')

plt.show()
