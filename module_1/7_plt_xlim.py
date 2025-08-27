# Функции plt.xlim() и plt.ylim() применяются для изменения размерности осей графика.
# Этим функциям передаются два числа - начало и конец того диапазона, который мы хотим видеть на нашем графике.

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

plt.plot(df['x'], df['y'])
plt.grid(color='grey', linestyle='--', linewidth=0.5)
plt.title('График зависимости признаков х и у', fontsize=14)
plt.xlabel(df.columns[0], fontsize=14, color='red')
plt.ylabel(df.columns[1], fontsize=14, color='red')

# Установить границы графика
plt.xlim(0, 26)
plt.ylim(0, 15)

plt.show()
