# 2.5 tick_params() - управление метками на графике (поворот, цвет, размер)

from matplotlib.ticker import AutoMinorLocator
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-np.pi, np.pi, 20)
cos_x = np.cos(x)
sin_x = np.sin(x)


fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot()
# или
# fig, ax = plt.subplots(figsize=(7, 5))


ax1 = ax.plot(x, cos_x, marker='o', c='c', linewidth=2)
ax2 = ax.plot(x, sin_x, marker='*', c='r', linewidth=2)

ax.tick_params(labelrotation=45, direction='inout', colors='red')

# labelrotation - варьирование угла наклона меток осей
# labelcolor - для изменения цветовой гаммы шрифта меток осей
# labelsize - позволяет менять размер шрифта меток координатных осей
# pad - позволяет варьировать расстоянием между метками оси и границей самой координатной оси
# direction - позволяет изменять направление этих отсечек ('in' (внутрь) и 'inout' (внутрь и наружу))
# labelcolor - меняет цвет меток осей координат;
# color - меняет цвет рисок;
# colors - меняет одновременно и цвет меток, и цвет рисок.

# Добавить промежуточные риски
ax.xaxis.set_minor_locator(AutoMinorLocator(5))
ax.yaxis.set_minor_locator(AutoMinorLocator(5))

# Добавить промежуточные значения на оси координат.
ax.tick_params(which='major', axis='x', pad=10)             # сместить основные метки x на 10
ax.tick_params(which='minor', labelsize=7, grid_alpha=0.2)  # установить размер доп. меток 7
ax.xaxis.set_minor_formatter('{x:.1f}')                     # для доп. меток выводить до десятые доли

# Нарисовать сетки для основной и доп. оси
ax.grid(which='both')

# which может принимать значения:
# major (по умолчанию) - основные метки
# 'minor' - промежуточные метки
# 'both' - все метки (основные и промежуточные)

plt.show()
