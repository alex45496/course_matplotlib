# Построение столбчатой диаграммы

import matplotlib.pyplot as plt
import pandas as pd

df_values = [['2019', 7238, 7239],
             ['2020', 7497, 7840],
             ['2021', 8997, 8410],
             ['2022', 9472, 9107]]
df_columns = ['Год',
              'Торговые площади Магнит, тыс. кв.м.',
              'Торговые площади X5Group, тыс. кв.м.'
              ]

df = pd.DataFrame(df_values, columns=df_columns)

# Вертикальное расположение столбцов
# plt.bar(df['Год'], df['Торговые площади X5Group, тыс. кв.м.'], width=0.4, color='green', alpha=0.6)
# width - уменьшить ширину столбцов

# Горизонтальное расположение столбцов
ax = plt.barh(df['Год'], df['Торговые площади Магнит, тыс. кв.м.'], height=0.4, color='red', alpha=0.6)
# height - уменьшить ширину столбцов

plt.title('Торговые площади X5Group')
plt.xlabel('Год')
plt.ylabel('Торговые площади, тыс. кв.м.')

# Добавить подписи к столбцам
plt.bar_label(ax, padding=5)
# padding - позволяет изменять расстояние от столбцов графика до их подписей


plt.show()