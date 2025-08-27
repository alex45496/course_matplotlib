# 2.1 figure(), axes(). Наносим координатные оси на график

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

fig = plt.figure(figsize=(7, 5), facecolor='olive')

# figsize - размер (на вход принимает кортеж с размерами)
# dpi - отвечающий за количество точек на дюйм
# facecolor - отвечает за заливку цветом области объекта

# Первый способ:
ax1 = plt.axes([0, 0, 0.5, 0.5])
ax2 = plt.axes([0.5, 0.5, 0.5, 0.5])

# Второй способ:
# ax = fig.add_axes([0, 0, 1, 1])

plt.show()
