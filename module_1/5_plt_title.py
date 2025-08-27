# 1.5 plt.title(). Создаём заголовок графика

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

plt.plot(df['x'], df['y'])
plt.grid(color='grey', linestyle='--', linewidth=0.5)

# Присвоить название рисунку
plt.title('График зависимости признаков \n переменных х и у', fontsize=18, color='red', alpha=0.5, loc='center')

plt.show()

# loc:
# 'center' (по умолчанию): Заголовок будет выровнен по центру графика.
# 'left': Заголовок будет выровнен по левому краю графика.
# 'right': Заголовок будет выровнен по правому краю графика.