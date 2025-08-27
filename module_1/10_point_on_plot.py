# 1.10 Варианты отображения точек на графике

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

# Отображение на графике точек пересечения
# возможные значения marker: 'o', '*', 's', 'x', 'X', 'P', 'p', 'D', '<', '>', '^', 'v'
# marker          - знак отображения на графике точки пересечения
# markersize      - размер маркера
# markeredgecolor - внешний контур точек на графике другого цвета
# markeredgewidth - ширина внешней области заполнения маркера
# markerfacecolor - заполнить внутреннюю поверхность маркера каким-либо другим цветом

# Если linestyle = None, то на графике будут только точки (график рассеяния)

plt.plot(df['x'], df['y'], color='green', linestyle='--', marker='D', markeredgecolor='yellow', markeredgewidth=4, markersize=10)

plt.show()
