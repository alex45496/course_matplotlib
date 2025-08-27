# 1.6 plt.xlabel(), plt.ylabel(). Присваиваем названия осям

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

plt.plot(df['x'], df['y'])
plt.grid(color='grey', linestyle='--', linewidth=0.5)
plt.title('График зависимости признаков х и у')

# Присваиваем названия осям
# labelpad - позволяет пододвигать текст наименования оси к осям или отодвигать от них.
# rotation - позволяет поворачивать текст наименования оси
plt.xlabel(df.columns[0], fontsize=14, color='red', labelpad=10)
plt.ylabel(df.columns[1], fontsize=14, color='red', labelpad=20, rotation=0)

# способ проще
# plt.xlabel('x')
# plt.ylabel('y')

plt.show()
