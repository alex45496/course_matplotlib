# 1.11 Строим несколько линий на одном графике

import matplotlib.pyplot as plt
import pandas as pd

values = {'x1': [2, 4, 8, 12, 15, 20, 25],
          'x2': [1, 3, 7, 10, 13, 18, 22],
          'y1': [0, 5, 4, 11, 12, 10, 9],
          'y2': [3, 10, 15, 6, 5, 2, 1]}

df = pd.DataFrame(values)

# Первый способ: нужно функции plt.plot() попарно передать значения для оси абсцисс и оси ординат.
plt.plot(df['x1'], df['y1'], df['x2'], df['y2'], df['x2']+2, df['y2']+2, linewidth=3, marker='o')
plt.show()

# Второй способ: использовать несколько функций plt.plot(), где каждая будет отвечать за построение одного графика.
# plt.plot(df['x1'],   df['y1'],   linewidth=3, marker='o')
# plt.plot(df['x2'],   df['y2'],   linewidth=3, marker='o')
# plt.plot(df['x2']+2, df['y2']+2, linewidth=3, marker='o')
#
# plt.show()

# если нам нужно вывести подряд несколько отдельных графиков,
# то после каждой функции plt.plot() требуется сделать вывод plt.show()
