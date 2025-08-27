# Гистограммы

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

np.random.seed(12)

arr = np.random.randn(1000)

plt.hist(x=arr, bins=30, edgecolor='black', color='blue')
# bins      - количество диапазонов, на которые будут разбиваться данные (по умолчанию 10)
# edgecolor - цвет границ столбцов
# color     - цвет столбцов
# histtype  - внешнее отображение гистограммы (по умолчанию - 'bar')
# orientation - позволяет сделать горизонтальное отображение столбцов (orientation='horizontal')


plt.show()
