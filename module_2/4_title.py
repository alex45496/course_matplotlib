# 2.4 Заголовок, названия и размерности осей

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = np.linspace(-np.pi, np.pi, 20)
cos_x = np.cos(x)
sin_x = np.sin(x)

fig = plt.figure(figsize=(7, 5))
ax = fig.add_subplot()


ax1 = ax.plot(x, cos_x, marker='o', c='c', linewidth=2)
ax2 = ax.plot(x, sin_x, marker='*', c='r', linewidth=2)

ax.legend(labels=['cos(x)', 'sin(x)'])
ax.grid(alpha=0.3)
ax.set_title('Графики тригонометрических функций')
ax.set_xlabel('х')
ax.set_ylabel('Функция от х')

ax.set_xlim(-4, 4)
ax.set_ylim(-1.5, 1.5)

plt.show()

# Axes.set_title() - используется для добавления и настройки заголовка оси
# fontsize - увеличивает шрифт заголовка
# fontweight - делает шрифт жирным
# color - изменяет цвет текста
# pad в функции Axes.set_title() управляет расстоянием (в пикселях) между заголовком графика и самой осью.
