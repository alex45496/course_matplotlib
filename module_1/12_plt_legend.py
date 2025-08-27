# 1.12 plt.legend(). Отображаем легенду на графике (отображение название линии на графике)

import matplotlib.pyplot as plt
import pandas as pd

values = {'x1': [2, 4, 8, 12, 15, 20, 25],
          'x2': [1, 3, 7, 10, 13, 18, 22],
          'y1': [0, 5, 4, 11, 12, 10, 9],
          'y2': [3, 10, 15, 6, 5, 2, 1]}

df = pd.DataFrame(values)

# 1 Способ:
# plt.plot(df['x1'], df['y1'], linewidth=3, marker='o', label='x1_y1')
# plt.plot(df['x2'], df['y2'], linewidth=3, marker='o', label='x2_y2')
#
# plt.legend()
# plt.show()

# Второй способ
plt.plot(df['x1'], df['y1'], linewidth=3, marker='o')
plt.plot(df['x2'], df['y2'], linewidth=3, marker='o')

plt.legend(['x1_y1', 'x2_y2'], loc=2, ncol=2, facecolor='lightgrey', edgecolor='red', labelcolor='green', fontsize=15)
# plt.legend(['x1_y1', 'x2_y2'], loc=(1.05, 0.45))
# plt.legend(['x1_y1', 'x2_y2'], loc=(-0.3, 0.45))
plt.show()

# Место расположения легенды относительно осей графика: параметром loc функции plt.legend()
# 'best' или 0
# 'upper right'  или 1
# 'upper left'  или 2
# 'lower left' или 3
# 'lower right' или 4
# 'right' или 5
# 'center left' или 6
# 'center right' или 7
# 'lower center' или 8
# 'upper center' или 9
# 'center' или 10

# ncol - количество колонок в легенде

# facecolor - изменить цвет заливки области отображения легенды

# edgecolor - поменять цвет внешней линии, обрамляющей область отображения легенды

# fontsize - меняет размер шрифта легенды

# labelcolor - позволяет менять цвет текста легенды
